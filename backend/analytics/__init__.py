"""
Crossroads AI Analytics & Database Package
"""

from analytics.database import engine, SessionLocal, Base, get_db, init_db, DB_PATH
from analytics.models import TrafficRecord, SignalHistory, EmergencyEvent, SimulationResult
from analytics.crud import (
    insert_traffic_record,
    insert_signal_history,
    insert_emergency_event,
    insert_simulation_result,
    get_recent_traffic_records,
    get_recent_signal_history,
    get_recent_emergency_events,
    get_recent_simulation_results,
    get_analytics_summary
)

__all__ = [
    "engine",
    "SessionLocal",
    "Base",
    "get_db",
    "init_db",
    "DB_PATH",
    "TrafficRecord",
    "SignalHistory",
    "EmergencyEvent",
    "SimulationResult",
    "insert_traffic_record",
    "insert_signal_history",
    "insert_emergency_event",
    "insert_simulation_result",
    "get_recent_traffic_records",
    "get_recent_signal_history",
    "get_recent_emergency_events",
    "get_recent_simulation_results",
    "get_analytics_summary"
]
