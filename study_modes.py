from study.mode import Mode,factor,target
from engine import simulate, Config
from dataclasses import asdict

def metrics(result):
    return {**result,'completion_rate':100*result['completed']/result['total'] if result['total'] else None,
            'peak_queue':max(row['queued'] for row in result['timeline']),
            'peak_workers':max(row['workers'] for row in result['timeline'])}
MODES={'performance':Mode('Workload and bottleneck analysis',simulate,metrics,
       ('completed','throughput','p95','mean_latency','dropped','pending','cpu','database',
        'completion_rate','peak_queue','peak_workers','worker_ticks'),
       asdict(Config()),(factor('/workers',2,4,8),factor('/cache',0,60)),
       (target('completion_rate','min',95),target('p95','max',5)))}
