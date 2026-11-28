"""
Crossroads AI - Database CRUD & Query Operations
Helper functions to insert traffic detections, signal history,
emergency events, and simulation summaries.
"""

import time
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import desc
from analytics.models import TrafficRecord, SignalHistory, EmergencyEvent, SimulationResult


def insert_traffic_record(
    db: Session,
    total_vehicles: int,
    categories: Dict[str, int],
    congestion_status: str,
    density_analysis: Optional[Dict[str, Any]] = None,
    source: str = "yolo_cctv",
    filename: Optional[str] = None
) -> TrafficRecord:
    """Inserts a new traffic detection record."""
    approaches = (density_analysis or {}).get("approaches", {})
    record = TrafficRecord(
        timestamp=time.time(),
        source=source,
        filename=filename,
        total_vehicles=total_vehicles,
        cars=categories.get("cars", 0),
        motorcycles=categories.get("motorcycles", 0),
        buses=categories.get("buses", 0),
        trucks=categories.get("trucks", 0),
        congestion_status=congestion_status,
        average_density=(density_analysis or {}).get("average_density", 0.0),
        average_queue_length=(density_analysis or {}).get("average_queue_length", 0.0),
        total_pcu_load=(density_analysis or {}).get("total_pcu_load", 0.0),
        north_density=approaches.get("north", {}).get("density", 0.0) if isinstance(approaches.get("north"), dict) else (approaches.get("north", 0.0) or 0.0),
        south_density=approaches.get("south", {}).get("density", 0.0) if isinstance(approaches.get("south"), dict) else (approaches.get("south", 0.0) or 0.0),
        east_density=approaches.get("east", {}).get("density", 0.0) if isinstance(approaches.get("east"), dict) else (approaches.get("east", 0.0) or 0.0),
        west_density=approaches.get("west", {}).get("density", 0.0) if isinstance(approaches.get("west"), dict) else (approaches.get("west", 0.0) or 0.0),
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def insert_signal_history(
    db: Session,
    phase_name: str,
    duration_sec: int,
    controller_mode: str = "adaptive",
    trigger_reason: str = "timer_expired",
    ns_green_time: int = 25,
    ew_green_time: int = 40
) -> SignalHistory:
    """Inserts a traffic signal state decision into audit history."""
    entry = SignalHistory(
        timestamp=time.time(),
        phase_name=phase_name,
        duration_sec=duration_sec,
        controller_mode=controller_mode,
        trigger_reason=trigger_reason,
        ns_green_time=ns_green_time,
        ew_green_time=ew_green_time
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


def insert_emergency_event(
    db: Session,
    approach: str,
    vehicle_type: str = "ambulance",
    duration_sec: int = 15,
    status: str = "active",
    message: Optional[str] = None
) -> EmergencyEvent:
    """Inserts an emergency vehicle priority preemption record."""
    event = EmergencyEvent(
        timestamp=time.time(),
        approach=approach.lower(),
        vehicle_type=vehicle_type.lower(),
        duration_sec=duration_sec,
        status=status,
        message=message
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


def insert_simulation_result(
    db: Session,
    mode: str,
    vehicle_rate: float,
    engine: str,
    total_steps: int,
    avg_waiting_time: float,
    avg_queue_length: float,
    throughput_vph: int,
    vehicles_passed: int,
    co2_reduction_pct: float
) -> SimulationResult:
    """Inserts simulation benchmarking results."""
    res = SimulationResult(
        timestamp=time.time(),
        mode=mode,
        vehicle_rate=vehicle_rate,
        engine=engine,
        total_steps=total_steps,
        avg_waiting_time=avg_waiting_time,
        avg_queue_length=avg_queue_length,
        throughput_vph=throughput_vph,
        vehicles_passed=vehicles_passed,
        co2_reduction_pct=co2_reduction_pct
    )
    db.add(res)
    db.commit()
    db.refresh(res)
    return res


# Query Helpers
def get_recent_traffic_records(db: Session, limit: int = 50) -> List[TrafficRecord]:
    return db.query(TrafficRecord).order_by(desc(TrafficRecord.id)).limit(limit).all()


def get_recent_signal_history(db: Session, limit: int = 50) -> List[SignalHistory]:
    return db.query(SignalHistory).order_by(desc(SignalHistory.id)).limit(limit).all()


def get_recent_emergency_events(db: Session, limit: int = 50) -> List[EmergencyEvent]:
    return db.query(EmergencyEvent).order_by(desc(EmergencyEvent.id)).limit(limit).all()


def get_recent_simulation_results(db: Session, limit: int = 50) -> List[SimulationResult]:
    return db.query(SimulationResult).order_by(desc(SimulationResult.id)).limit(limit).all()


def get_analytics_summary(db: Session) -> Dict[str, Any]:
    """Computes aggregated KPIs from database tables."""
    total_traffic_logs = db.query(TrafficRecord).count()
    total_signal_changes = db.query(SignalHistory).count()
    total_emergencies = db.query(EmergencyEvent).count()
    total_sim_runs = db.query(SimulationResult).count()

    latest_traffic = db.query(TrafficRecord).order_by(desc(TrafficRecord.id)).first()
    latest_emergency = db.query(EmergencyEvent).order_by(desc(EmergencyEvent.id)).first()

    return {
        "total_traffic_records": total_traffic_logs,
        "total_signal_changes": total_signal_changes,
        "total_emergency_events": total_emergencies,
        "total_simulation_runs": total_sim_runs,
        "latest_detection": latest_traffic.to_dict() if latest_traffic else None,
        "latest_emergency": latest_emergency.to_dict() if latest_emergency else None,
    }
