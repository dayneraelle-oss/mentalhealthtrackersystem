from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from app.models.reminder import Reminder, ReminderLog
from datetime import datetime, timedelta
from typing import List, Dict, Optional


def schedule_reminder(scheduled_time: str, frequency: str) -> datetime:
    """Calculate the next send time for a reminder."""
    return ReminderService.calculate_next_send(scheduled_time, frequency)


class ReminderService:
    """Service for reminder-related operations."""
    
    @staticmethod
    def schedule_reminder(scheduled_time: str, frequency: str) -> datetime:
        """
        Calculate the next send time for a reminder.
        
        Args:
            scheduled_time: Time in HH:MM format
            frequency: Reminder frequency
        
        Returns:
            Next send datetime
        """
        frequency = getattr(frequency, "value", frequency)
        now = datetime.utcnow()
        hour, minute = map(int, scheduled_time.split(':'))
        
        next_send = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
        
        # If the time has already passed today, schedule for tomorrow
        if next_send <= now:
            next_send += timedelta(days=1)
        
        # Adjust based on frequency
        if frequency == "weekly":
            next_send += timedelta(weeks=1)
        elif frequency == "biweekly":
            next_send += timedelta(weeks=2)
        elif frequency == "monthly":
            next_send += timedelta(days=30)
        elif frequency == "yearly":
            next_send += timedelta(days=365)
        
        return next_send
    
    @staticmethod
    def get_pending_reminders(db: Session) -> List[Reminder]:
        """
        Get all reminders that need to be sent now.
        
        Args:
            db: Database session
        
        Returns:
            List of pending reminders
        """
        now = datetime.utcnow()
        return db.query(Reminder).filter(
            Reminder.is_active == True,
            Reminder.next_send <= now
        ).all()
    
    @staticmethod
    def get_user_pending_reminders(user_id: int, db: Session) -> List[Reminder]:
        """Get pending reminders for a specific user."""
        now = datetime.utcnow()
        return db.query(Reminder).filter(
            Reminder.user_id == user_id,
            Reminder.is_active == True,
            Reminder.next_send <= now
        ).all()
    
    @staticmethod
    def send_reminder(reminder_id: int, db: Session) -> bool:
        """
        Send a reminder and log it.
        
        Args:
            reminder_id: ID of the reminder
            db: Database session
        
        Returns:
            True if sent successfully
        """
        reminder = db.query(Reminder).filter(Reminder.id == reminder_id).first()
        if not reminder:
            return False
        
        try:
            # Log the reminder send
            log = ReminderLog(
                reminder_id=reminder_id,
                user_id=reminder.user_id,
                status="sent",
                sent_at=datetime.utcnow()
            )
            
            # Update reminder's last_sent and next_send
            reminder.last_sent = datetime.utcnow()
            reminder.next_send = ReminderService.calculate_next_send(
                reminder.scheduled_time,
                reminder.frequency
            )
            
            db.add(log)
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            
            # Log the failure
            log = ReminderLog(
                reminder_id=reminder_id,
                user_id=reminder.user_id,
                status="failed",
                sent_at=datetime.utcnow(),
                error_message=str(e)
            )
            db.add(log)
            db.commit()
            return False
    
    @staticmethod
    def calculate_next_send(scheduled_time: str, frequency: str) -> datetime:
        """
        Calculate the next send time for a reminder.
        
        Args:
            scheduled_time: Time in HH:MM format
            frequency: Reminder frequency
        
        Returns:
            Next send datetime
        """
        frequency = getattr(frequency, "value", frequency)
        now = datetime.utcnow()
        hour, minute = map(int, scheduled_time.split(':'))
        
        next_send = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
        
        if next_send <= now:
            next_send += timedelta(days=1)
        
        # Adjust based on frequency
        if frequency == "weekly":
            next_send += timedelta(weeks=1)
        elif frequency == "biweekly":
            next_send += timedelta(weeks=2)
        elif frequency == "monthly":
            next_send += timedelta(days=30)
        elif frequency == "yearly":
            next_send += timedelta(days=365)
        
        return next_send
    
    @staticmethod
    def get_reminder_statistics(user_id: int, db: Session) -> Dict:
        """
        Get reminder statistics for a user.
        
        Args:
            user_id: ID of the user
            db: Database session
        
        Returns:
            Dictionary with reminder statistics
        """
        reminders = db.query(Reminder).filter(Reminder.user_id == user_id).all()
        active = db.query(Reminder).filter(
            Reminder.user_id == user_id,
            Reminder.is_active == True
        ).all()
        
        logs = db.query(ReminderLog).filter(
            ReminderLog.user_id == user_id
        ).all()
        
        sent = [l for l in logs if l.status == "sent"]
        failed = [l for l in logs if l.status == "failed"]
        
        success_rate = (len(sent) / len(logs) * 100) if logs else 0
        
        # Get reminder types
        reminder_types = {}
        for reminder in reminders:
            rt = reminder.reminder_type
            if rt not in reminder_types:
                reminder_types[rt] = 0
            reminder_types[rt] += 1
        
        return {
            "total_reminders": len(reminders),
            "active_reminders": len(active),
            "total_sent": len(sent),
            "total_failed": len(failed),
            "success_rate": round(success_rate, 2),
            "reminder_types": reminder_types
        }
    
    @staticmethod
    def get_upcoming_reminders(user_id: int, hours: int, db: Session) -> List[Reminder]:
        """
        Get reminders scheduled for the next N hours.
        
        Args:
            user_id: ID of the user
            hours: Look ahead period
            db: Database session
        
        Returns:
            List of upcoming reminders
        """
        now = datetime.utcnow()
        future = now + timedelta(hours=hours)
        
        return db.query(Reminder).filter(
            Reminder.user_id == user_id,
            Reminder.is_active == True,
            Reminder.next_send >= now,
            Reminder.next_send <= future
        ).order_by(Reminder.next_send).all()
    
    @staticmethod
    def get_reminder_logs(user_id: int, db: Session, days: int = 30) -> List[ReminderLog]:
        """
        Get reminder logs for a user.
        
        Args:
            user_id: ID of the user
            db: Database session
            days: How many days back to look
        
        Returns:
            List of reminder logs
        """
        date_from = datetime.utcnow() - timedelta(days=days)
        
        return db.query(ReminderLog).filter(
            ReminderLog.user_id == user_id,
            ReminderLog.sent_at >= date_from
        ).order_by(ReminderLog.sent_at.desc()).all()
    
    @staticmethod
    def get_reminder_effectiveness(reminder_id: int, db: Session) -> Dict:
        """
        Get effectiveness metrics for a reminder.
        
        Args:
            reminder_id: ID of the reminder
            db: Database session
        
        Returns:
            Dictionary with effectiveness metrics
        """
        logs = db.query(ReminderLog).filter(
            ReminderLog.reminder_id == reminder_id
        ).all()
        
        sent = [l for l in logs if l.status == "sent"]
        opened = [l for l in logs if l.opened_at is not None]
        clicked = [l for l in logs if l.clicked_at is not None]
        
        open_rate = (len(opened) / len(sent) * 100) if sent else 0
        click_rate = (len(clicked) / len(sent) * 100) if sent else 0
        
        # Average time to open
        avg_open_time = None
        if opened:
            open_times = [
                (l.opened_at - l.sent_at).total_seconds() / 60
                for l in opened if l.opened_at and l.sent_at
            ]
            if open_times:
                avg_open_time = sum(open_times) / len(open_times)
        
        return {
            "total_sent": len(sent),
            "total_opened": len(opened),
            "total_clicked": len(clicked),
            "open_rate": round(open_rate, 2),
            "click_rate": round(click_rate, 2),
            "average_open_time_minutes": round(avg_open_time, 2) if avg_open_time else None
        }
    
    @staticmethod
    def snooze_reminder(reminder_id: int, minutes: int, db: Session) -> Reminder:
        """
        Snooze a reminder for N minutes.
        
        Args:
            reminder_id: ID of the reminder
            minutes: Number of minutes to snooze
            db: Database session
        
        Returns:
            Updated reminder
        """
        reminder = db.query(Reminder).filter(Reminder.id == reminder_id).first()
        if not reminder:
            return None
        
        reminder.next_send = datetime.utcnow() + timedelta(minutes=minutes)
        db.commit()
        db.refresh(reminder)
        return reminder
    
    @staticmethod
    def dismiss_reminder(reminder_id: int, db: Session) -> ReminderLog:
        """
        Log a reminder as dismissed.
        
        Args:
            reminder_id: ID of the reminder
            db: Database session
        
        Returns:
            Reminder log entry
        """
        reminder = db.query(Reminder).filter(Reminder.id == reminder_id).first()
        if not reminder:
            return None
        
        log = ReminderLog(
            reminder_id=reminder_id,
            user_id=reminder.user_id,
            status="dismissed",
            sent_at=datetime.utcnow()
        )
        db.add(log)
        db.commit()
        db.refresh(log)
        return log


# Create singleton instance
reminder_service = ReminderService()
