CREATE TABLE IF NOT EXISTS neuro_assessments (
    time         TIMESTAMPTZ NOT NULL,
    patient_id   BIGINT      NOT NULL,
    gcs_total    SMALLINT    NOT NULL,
    gcs_eye      SMALLINT,
    gcs_verbal   SMALLINT,
    gcs_motor    SMALLINT,
    CONSTRAINT neuro_assessments_patient_fk    FOREIGN KEY (patient_id) REFERENCES patients (id) ON DELETE CASCADE,
    CONSTRAINT neuro_assessments_total_chk     CHECK (gcs_total  BETWEEN 3 AND 15),
    CONSTRAINT neuro_assessments_eye_chk       CHECK (gcs_eye    IS NULL OR gcs_eye    BETWEEN 1 AND 4),
    CONSTRAINT neuro_assessments_verbal_chk    CHECK (gcs_verbal IS NULL OR gcs_verbal BETWEEN 1 AND 5),
    CONSTRAINT neuro_assessments_motor_chk     CHECK (gcs_motor  IS NULL OR gcs_motor  BETWEEN 1 AND 6),
    CONSTRAINT neuro_assessments_uniq          UNIQUE (patient_id, time)
);

SELECT create_hypertable(
    'neuro_assessments',
    by_range('time', INTERVAL '7 days'),
    if_not_exists => TRUE
);

SELECT add_dimension(
    'neuro_assessments',
    by_hash('patient_id', 4),
    if_not_exists => TRUE
);

CREATE INDEX IF NOT EXISTS neuro_assessments_patient_time_idx
    ON neuro_assessments (patient_id, time DESC);

COMMENT ON TABLE  neuro_assessments              IS '환자 의식수준(GCS) 평가 시계열 데이터';
COMMENT ON COLUMN neuro_assessments.time         IS '평가 시각';
COMMENT ON COLUMN neuro_assessments.patient_id   IS '환자 식별자 (patients.id)';
COMMENT ON COLUMN neuro_assessments.gcs_total    IS 'GCS 총점 (3-15)';
COMMENT ON COLUMN neuro_assessments.gcs_eye      IS 'GCS 개안 반응 (1-4, Eye)';
COMMENT ON COLUMN neuro_assessments.gcs_verbal   IS 'GCS 언어 반응 (1-5, Verbal)';
COMMENT ON COLUMN neuro_assessments.gcs_motor    IS 'GCS 운동 반응 (1-6, Motor)';

ALTER TABLE neuro_assessments SET (
    timescaledb.compress,
    timescaledb.compress_segmentby = 'patient_id',
    timescaledb.compress_orderby   = 'time DESC'
);

SELECT add_compression_policy('neuro_assessments', INTERVAL '30 days', if_not_exists => TRUE);

SELECT add_retention_policy('neuro_assessments', INTERVAL '730 days', if_not_exists => TRUE);