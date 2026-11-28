"""
Crossroads AI - SQLAlchemy Database Models
Persistent relational schema for traffic analytics, signal history,
emergency events, and SUMO simulation runs.
"""

from datetime import datetime
from sqlalchemy import Column, Integer, Float, String, DateTime, Text
from analytics.database import Base


class TrafficRecord(Base):
    """
    Stores periodic and event-driven vehicle detection summaries.
    Does NOT store raw video frames, saving storage while preserving analytical fidelity.
    """
    __tablename__ = "traffic_records"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    timestamp = Column(Float, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    source = Column(String(50), default="yolo_cctv")  # "yolo_cctv", "demo_preset", "telemetry"
    filename = Column(String(255), nullable=True)

    # Vehicle counts by category
    total_vehicles = Column(Integer, default=0)
    cars = Column(Integer, default=0)
    motorcycles = Column(Integer, default=0)
    buses = Column(Integer, default=0)
    trucks = Column(Integer, default=0)

    # Congestion & Queue metrics
    congestion_status = Column(String(20), default="LOW")  # "LOW", "MEDIUM", "HIGH"
    average_density = Column(Float, default=0.0)
    average_queue_length = Column(Float, default=0.0)
    total_pcu_load = Column(Float, default=0.0)

    # 4-Way Approach Densities
    north_density = Column(Float, default=0.0)
    south_density = Column(Float, default=0.0)
    east_density = Column(Float, default=0.0)
    west_density = Column(Float, default=0.0)

    def to_dict(self):
        return {
            "id": self.id,
            "timestamp": self.timestamp,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "source": self.source,
            "filename": self.filename,
            "total_vehicles": self.total_vehicles,
            "categories": {
                "cars": self.cars,
                "motorcycles": self.motorcycles,
                "buses": self.buses,
                "trucks": self.trucks
            },
            "congestion_status": self.congestion_status,
            "average_density": self.average_density,
            "average_queue_length": self.average_queue_length,
            "total_pcu_load": self.total_pcu_load,
            "approaches": {
                "north": self.north_density,
                "south": self.south_density,
                "east": self.east_density,
                "west": self.west_density
            }
        }


class SignalHistory(Base):
    """
    Logs every traffic signal phase transition, duration, and decision reason.
    Provides complete auditability for adaptive signal decisions.
    """
    __tablename__ = "signal_history"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    timestamp = Column(Float, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    phase_name = Column(String(50), nullable=False)  # "EAST_WEST_GREEN", "TRANSITION_YELLOW", "ALL_RED_CLEARANCE", "NORTH_SOUTH_GREEN"
    duration_sec = Column(Integer, default=0)
    controller_mode = Column(String(20), default="adaptive")  # "adaptive", "fixed", "emergency"
    trigger_reason = Column(String(100), default="timer_expired")  # "density_quota", "emergency_preemption", "timer_expired"

    ns_green_time = Column(Integer, default=25)
    ew_green_time = Column(Integer, default=40)

    def to_dict(self):
        return {
            "id": self.id,
            "timestamp": self.timestamp,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "phase_name": self.phase_name,
            "duration_sec": self.duration_sec,
            "controller_mode": self.controller_mode,
            "trigger_reason": self.trigger_reason,
            "ns_green_time": self.ns_green_time,
            "ew_green_time": self.ew_green_time
        }


class EmergencyEvent(Base):
    """
    Records emergency vehicle priority preemptions, requesting corridors,
    and transition clearances.
    """
    __tablename__ = "emergency_events"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    timestamp = Column(Float, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    approach = Column(String(20), nullable=False)  # "north", "south", "east", "west"
    vehicle_type = Column(String(30), default="ambulance")  # "ambulance", "fire_truck", "police"
    duration_sec = Column(Integer, default=15)
    status = Column(String(20), default="active")  # "active", "completed", "preempted"
    message = Column(Text, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "timestamp": self.timestamp,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "approach": self.approach,
            "vehicle_type": self.vehicle_type,
            "duration_sec": self.duration_sec,
            "status": self.status,
            "message": self.message
        }


class SimulationResult(Base):
    """
    Persists benchmarking metrics from completed or stopped SUMO / discrete-event runs.
    """
    __tablename__ = "simulation_results"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    timestamp = Column(Float, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    mode = Column(String(20), default="adaptive")  # "adaptive", "fixed"
    vehicle_rate = Column(Float, default=0.5)
    engine = Column(String(30), default="fallback")  # "sumo", "fallback"

    total_steps = Column(Integer, default=0)
    avg_waiting_time = Column(Float, default=0.0)
    avg_queue_length = Column(Float, default=0.0)
    throughput_vph = Column(Integer, default=0)
    vehicles_passed = Column(Integer, default=0)
    co2_reduction_pct = Column(Float, default=0.0)

    def to_dict(self):
        return {
            "id": self.id,
            "timestamp": self.timestamp,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "mode": self.mode,
            "vehicle_rate": self.vehicle_rate,
            "engine": self.engine,
            "total_steps": self.total_steps,
            "avg_waiting_time": self.avg_waiting_time,
            "avg_queue_length": self.avg_queue_length,
            "throughput_vph": self.throughput_vph,
            "vehicles_passed": self.vehicles_passed,
            "co2_reduction_pct": self.co2_reduction_pct
        }
