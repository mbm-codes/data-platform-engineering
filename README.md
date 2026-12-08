# data-platform-engineering


systems/
├── occ.py                    ← already there
├── retry.py                  ← already there
├── consistent_hashing.py     ← new
├── bloom_filter.py           ← new
├── idempotent_processor.py   ← new
└── outbox_pattern.py         ← new

kafka/
├── cdc_consumer.py           ← already there
├── dlq_processor.py          ← new
├── log_compaction.py         ← new
├── event_replay.py           ← new
└── idempotent_consumer.py    ← new

sql/
├── sessionization.sql        ← already there
├── cdc_latest_state.sql      ← already there
└── cohort_retention.sql      ← already there

spark/
├── scd2_merge.py             ← new
├── cdc_merge.py              ← new
├── sessionization.py         ← new
└── skew_handling.py          ← new

data_quality/
├── dq_engine.py              ← new
├── schema_compatibility.py   ← new
└── pipeline_validation.py    ← new
