CREATE TABLE IF NOT EXISTS glucose_readings (
    time             TIMESTAMPTZ NOT NULL,
    patient_id       BIGINT      NOT NULL,
    glucose_mg_dl    SMALLINT    NOT NULL,
    sample_type      TEXT        NOT NULL DEFAULT 'capillary',
    CONSTRAINT glucose_readings_patient_fk     FOREIGN KEY (patient_id) REFERENCES patients (id) ON DELETE CASCADE,
    CONSTRAINT glucose_readings_value_chk      CHECK (glucose_mg_dl BETWEEN 10 AND 1000),
    CONSTRAINT glucose_readings_sample_chk     CHECK (sample_type IN ('capillary', 'venous', 'arterial')),
    CONSTRAINT glucose_readings_uniq           UNIQUE (patient_id, time)
);

SELECT create_hypertable(
    'glucose_readings',
    by_range('time', INTERVAL '7 days'),
    if_not_exists => TRUE
);

SELECT add_dimension(
    'glucose_readings',
    by_hash('patient_id', 4),
    if_not_exists => TRUE
);

CREATE INDEX IF NOT EXISTS glucose_readings_patient_time_idx
    ON glucose_readings (patient_id, time DESC);

COMMENT ON TABLE  glucose_readings                IS '환자 혈당 측정 시계열 데이터';
COMMENT ON COLUMN glucose_readings.time           IS '측정 시각';
COMMENT ON COLUMN glucose_readings.patient_id     IS '환자 식별자 (patients.id)';
COMMENT ON COLUMN glucose_readings.glucose_mg_dl  IS '혈당 (mg/dL)';
COMMENT ON COLUMN glucose_readings.sample_type    IS '검체 종류 (capillary: 모세관, venous: 정맥, arterial: 동맥)';

ALTER TABLE glucose_readings SET (
    timescaledb.compress,
    timescaledb.compress_segmentby = 'patient_id',
    timescaledb.compress_orderby   = 'time DESC'
);

SELECT add_compression_policy('glucose_readings', INTERVAL '30 days', if_not_exists => TRUE);

SELECT add_retention_policy('glucose_readings', INTERVAL '730 days', if_not_exists => TRUE);