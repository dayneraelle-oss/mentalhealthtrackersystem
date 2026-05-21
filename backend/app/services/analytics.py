import json
from collections import Counter, defaultdict
from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from app.models.mood import Mood
from app.models.trigger import TriggerLog, TriggerPattern


MOOD_SCORES = {
    "very_sad": 1,
    "sad": 2,
    "neutral": 3,
    "happy": 4,
    "very_happy": 5,
}


def get_mood_analytics(user_id: int, days: int, db: Session) -> dict:
    from_date = datetime.utcnow() - timedelta(days=days)
    moods = (
        db.query(Mood)
        .filter(Mood.user_id == user_id, Mood.created_at >= from_date)
        .order_by(Mood.created_at.asc())
        .all()
    )

    mood_counter = Counter(mood.mood_level.value for mood in moods)
    emotion_counter = Counter(
        mood.emotion.value for mood in moods if mood.emotion is not None
    )
    trend_groups: dict[str, list[Mood]] = defaultdict(list)
    for mood in moods:
        trend_groups[mood.created_at.date().isoformat()].append(mood)

    trends = []
    for date_key, entries in sorted(trend_groups.items()):
        avg_score = sum(MOOD_SCORES[e.mood_level.value] for e in entries) / len(entries)
        nearest_level = min(
            MOOD_SCORES,
            key=lambda mood_name: abs(MOOD_SCORES[mood_name] - avg_score),
        )
        trends.append(
            {
                "date": date_key,
                "mood_level": nearest_level,
                "average_stress": round(
                    sum(entry.stress_level for entry in entries) / len(entries), 2
                ),
                "entry_count": len(entries),
            }
        )

    avg_sleep = [m.sleep_quality for m in moods if m.sleep_quality is not None]
    return {
        "user_id": user_id,
        "period_days": days,
        "total_entries": len(moods),
        "average_stress": round(
            sum(m.stress_level for m in moods) / len(moods), 2
        )
        if moods
        else 0,
        "most_common_mood": mood_counter.most_common(1)[0][0] if mood_counter else "none",
        "most_common_emotion": emotion_counter.most_common(1)[0][0]
        if emotion_counter
        else None,
        "average_sleep_quality": round(sum(avg_sleep) / len(avg_sleep), 2)
        if avg_sleep
        else None,
        "trends": trends,
        "mood_distribution": dict(mood_counter),
    }


def get_mood_trends(user_id: int, time_range: str, db: Session) -> dict:
    days_map = {"day": 1, "week": 7, "month": 30, "year": 365}
    days = days_map.get(time_range, 7)
    analytics = get_mood_analytics(user_id=user_id, days=days, db=db)
    return {
        "user_id": user_id,
        "time_range": time_range,
        "trend_data": analytics["trends"],
        "overall_trend": analytics["most_common_mood"],
    }


def analyze_trigger_patterns(user_id: int, days: int, db: Session) -> list[TriggerPattern]:
    from_date = datetime.utcnow() - timedelta(days=days)
    logs = (
        db.query(TriggerLog)
        .filter(TriggerLog.user_id == user_id, TriggerLog.occurred_at >= from_date)
        .all()
    )
    grouped_logs: dict[int, list[TriggerLog]] = defaultdict(list)
    for log in logs:
        grouped_logs[log.trigger_id].append(log)

    patterns: list[TriggerPattern] = []
    for trigger_id, trigger_logs in grouped_logs.items():
        if len(trigger_logs) < 2:
            continue

        avg_before = sum(
            log.stress_level_before or 0 for log in trigger_logs
        ) / len(trigger_logs)
        avg_after = sum(
            log.stress_level_after or 0 for log in trigger_logs
        ) / len(trigger_logs)
        confidence = min(100.0, float(len(trigger_logs) * 20))
        factors = {
            "locations": [log.location for log in trigger_logs if log.location],
            "people": [log.people_involved for log in trigger_logs if log.people_involved],
        }
        pattern_name = f"Trigger {trigger_id} recurring pattern"
        pattern = (
            db.query(TriggerPattern)
            .filter(
                TriggerPattern.user_id == user_id,
                TriggerPattern.pattern_name == pattern_name,
            )
            .first()
        )
        if pattern is None:
            pattern = TriggerPattern(
                user_id=user_id,
                pattern_name=pattern_name,
                description="Automatically generated from trigger logs.",
                triggers=json.dumps([trigger_id]),
            )
            db.add(pattern)

        pattern.occurrence_count = len(trigger_logs)
        pattern.confidence_score = confidence
        pattern.common_factors = json.dumps(factors)
        pattern.recommended_strategies = (
            "Review coping strategies that lowered stress after the incident."
        )
        pattern.last_detected = max(log.occurred_at for log in trigger_logs)
        pattern.updated_at = datetime.utcnow()
        pattern.description = (
            f"Average stress moved from {avg_before:.1f} to {avg_after:.1f}."
        )
        patterns.append(pattern)

    db.commit()
    for pattern in patterns:
        db.refresh(pattern)
    return patterns
