"""Deterministic discrete-time workload model; times are simulated, not measured."""
from collections import deque
from dataclasses import dataclass, asdict
import random
import math


@dataclass(frozen=True)
class Config:
    ticks: int = 60
    traffic: int = 30
    workers: int = 3
    capacity: int = 10
    queue_limit: int = 150
    cache: int = 0
    db_capacity: int = 20
    autoscale: bool = False
    max_workers: int = 8
    pattern: str = 'steady'
    seed: int = 42

    @classmethod
    def parse(cls, data):
        if not isinstance(data, dict) or set(data) - set(cls.__dataclass_fields__):
            raise ValueError('Invalid configuration fields')
        c = cls(**data)
        for key, low, high in [('ticks',1,300),('traffic',0,500),('workers',1,32),('capacity',1,100),('queue_limit',0,5000),('cache',0,100),('db_capacity',1,1000),('max_workers',1,32),('seed',0,2147483647)]:
            value = getattr(c,key)
            if type(value) is not int or not low <= value <= high:
                raise ValueError(f'{key} must be an integer between {low} and {high}')
        if type(c.autoscale) is not bool or c.max_workers < c.workers:
            raise ValueError('Invalid scaling configuration')
        if c.pattern not in ('steady','burst','ramp','random'):
            raise ValueError('Invalid traffic pattern')
        return c


def percentile(values, q):
    return sorted(values)[max(0, math.ceil(len(values)*q)-1)] if values else 0


def arrivals(c, tick, rng):
    if c.pattern == 'burst':
        return c.traffic * (3 if tick % 10 in (4,5,6) else 1)
    if c.pattern == 'ramp':
        return c.traffic * (tick+1) // c.ticks
    if c.pattern == 'random':
        return rng.randint(0,c.traffic*2)
    return c.traffic


def simulate(data):
    c = Config.parse(data)
    rng = random.Random(c.seed)
    queue = deque()
    timeline, latencies = [], []
    workers = c.workers
    total = completed = dropped = hits = 0
    for tick in range(c.ticks):
        incoming = arrivals(c,tick,rng)
        total += incoming
        # Cached requests bypass the database, but still consume worker capacity.
        queue.extend((tick,rng.randrange(100)<c.cache) for _ in range(incoming))
        if c.autoscale and len(queue)>workers*c.capacity and workers<c.max_workers:
            workers += 1
        elif c.autoscale and len(queue)<(workers-1)*c.capacity and workers>c.workers:
            workers -= 1
        done = db = cached = 0
        while queue and done < workers*c.capacity:
            start, hit = queue[0]
            if not hit and db >= c.db_capacity:
                break
            queue.popleft()
            db += int(not hit)
            cached += int(hit)
            done += 1
            latencies.append(tick-start+1)
        lost = max(0,len(queue)-c.queue_limit)
        for _ in range(lost):
            queue.pop()
        completed += done
        dropped += lost
        hits += cached
        timeline.append(dict(tick=tick+1,arrivals=incoming,completed=done,dropped=lost,queued=len(queue),workers=workers,cpu=round(100*done/(workers*c.capacity),2),database=round(100*db/c.db_capacity,2),cache_hits=cached))
    cpu = sum(r['cpu'] for r in timeline)/c.ticks
    database = sum(r['database'] for r in timeline)/c.ticks
    tips = []
    if database >= 80: tips.append('Database saturation: compare increased database capacity or caching.')
    if cpu >= 80: tips.append('Worker saturation: compare additional workers or autoscaling.')
    if dropped or queue: tips.append('Backlog detected: reduce incoming load or increase processing capacity.')
    if not tips: tips.append('No sustained saturation detected under this workload.')
    return dict(config=asdict(c),timeline=timeline,total=total,completed=completed,dropped=dropped,pending=len(queue),throughput=round(completed/c.ticks,2),p95=percentile(latencies,.95),mean_latency=round(sum(latencies)/len(latencies),2) if latencies else 0,cpu=round(cpu,2),database=round(database,2),cache_hits=hits,worker_ticks=sum(r['workers'] for r in timeline),recommendations=tips)


def compare(data):
    c = Config.parse(data)
    base = asdict(c)
    variants = {'Baseline':base,'Caching':{**base,'cache':max(60,c.cache)},'More workers':{**base,'workers':min(32,c.workers*2),'max_workers':max(c.max_workers,min(32,c.workers*2))},'Database tuning':{**base,'db_capacity':min(1000,c.db_capacity*2)},'Autoscaling':{**base,'autoscale':True,'max_workers':min(32,max(c.max_workers,c.workers+4))}}
    return {name:simulate(config) for name,config in variants.items()}
