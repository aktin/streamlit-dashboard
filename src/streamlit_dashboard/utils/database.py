import os

import pandas as pd
import streamlit as st

import redis


@st.cache_resource
def get_redis_client() -> redis.Redis:
  """Get a redis client."""
  return redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", "6379")),
    decode_responses=True,
  )


@st.cache_data(ttl=30)
def load_data(_redis_client: redis.Redis) -> pd.DataFrame:
  """Load patient data from Redis database."""
  patient_ids = _redis_client.smembers("patients")
  df = pd.DataFrame([_redis_client.hgetall(f"patient:{str(pid)}") for pid in patient_ids])
  return df
