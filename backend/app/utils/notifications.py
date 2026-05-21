import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from typing import List, Optional, Dict
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)


class EmailNotification:
    """Handle email notifications."""
    
    @staticmethod
    def send_email(
        recipient: str,
        subject: str,
        body: str,
        html_body: Optional[str] = None
    ) -> bool:
        """
        Send an email notification.
        
        Args:
            recipient: Email address to send to
            subject: Email subject
            body: Plain text email body
            html_body: HTML email body (optional)
        
        Returns:
            True if sent successfully
        """
        try:
            msg = MIMEMultipart("alternative")
            msg["Subject"] = subject
            msg["From"] = settings.MAIL_FROM
            msg["To"] = recipient
            
            # Attach plain text version
            part1 = MIMEText(body, "plain")
            msg.attach(part1)
            
            # Attach HTML version if provided
            if html_body:
                part2 = MIMEText(html_body, "html")
                msg.attach(part2)
            
            # Send email
            with smtplib.SMTP(settings.MAIL_SERVER, settings.MAIL_PORT) as server:
                server.starttls()
                server.login(settings.MAIL_USERNAME, settings.MAIL_PASSWORD)
                server.sendmail(settings.MAIL_FROM, recipient, msg.as_string())
            
            logger.info(f"Email sent successfully to {recipient}")
            return True
        except Exception as e:
            logger.error(f"Failed to send email to {recipient}: {str(e)}")
            return False
    
    @staticmethod
    def send_reminder_email(user_email: str, reminder_title: str, reminder_description: str) -> bool:
        """Send a reminder email."""
        subject = f"🔔 Reminder: {reminder_title}"
        body = f"""
Hi,

This is your reminder: {reminder_title}

{reminder_description}

Take a moment to check in with yourself.

Best regards,
Mental Health Tracker Team
        """
        
        html_body = f"""
<html>
    <body style="font-family: Arial, sans-serif; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #4ECDC4;">🔔 Reminder: {reminder_title}</h2>
            <p>{reminder_description}</p>
            <p style="color: #666;">Take a moment to check in with yourself.</p>
            <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
            <p style="font-size: 12px; color: #999;">
                Mental Health Tracker Team
            </p>
        </div>
    </body>
</html>
        """
        
        return EmailNotification.send_email(user_email, subject, body, html_body)
    
    @staticmethod
    def send_wellness_check_email(user_email: str, user_name: str) -> bool:
        """Send a daily wellness check email."""
        subject = "💙 Daily Wellness Check-in"
        body = f"""
Hi {user_name},

It's time for your daily wellness check-in!

Take a few minutes to log your mood, stress level, and any thoughts or feelings.
This simple practice can help you better understand your emotional patterns.

How are you feeling today?

- Click the link below to start your check-in
- Share your mood and emotions
- Add any notes you'd like to remember

Best regards,
Mental Health Tracker Team
        """
        
        html_body = f"""
<html>
    <body style="font-family: Arial, sans-serif; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #4ECDC4;">💙 Daily Wellness Check-in</h2>
            <p>Hi {user_name},</p>
            <p>It's time for your daily wellness check-in!</p>
            <p>Take a few minutes to log your mood, stress level, and any thoughts or feelings.
            This simple practice can help you better understand your emotional patterns.</p>
            
            <h3 style="color: #4ECDC4;">How are you feeling today?</h3>
            <ul>
                <li>Share your mood and emotions</li>
                <li>Log your stress level</li>
                <li>Add any notes you'd like to remember</li>
            </ul>
            
            <p style="margin-top: 30px;">
                <a href="{settings.CORS_ORIGINS[0]}" 
                   style="background-color: #4ECDC4; color: white; padding: 12px 24px; 
                          text-decoration: none; border-radius: 5px; display: inline-block;">
                    Start Your Check-in
                </a>
            </p>
            
            <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
            <p style="font-size: 12px; color: #999;">
                Mental Health Tracker Team
            </p>
        </div>
    </body>
</html>
        """
        
        return EmailNotification.send_email(user_email, subject, body, html_body)
    
    @staticmethod
    def send_goal_milestone_email(user_email: str, user_name: str, 
                                  goal_title: str, milestone_title: str) -> bool:
        """Send a goal milestone completion email."""
        subject = f"🎉 Milestone Achieved: {milestone_title}"
        body = f"""
Hi {user_name},

Congratulations! 🎉

You've completed a milestone on your goal: {goal_title}
Milestone: {milestone_title}

This is great progress! Keep up the momentum and continue working towards your goal.

Best regards,
Mental Health Tracker Team
        """
        
        html_body = f"""
<html>
    <body style="font-family: Arial, sans-serif; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #95E1D3;">🎉 Milestone Achieved: {milestone_title}</h2>
            <p>Hi {user_name},</p>
            <p>Congratulations! You've completed a milestone on your goal:</p>
            <p style="background-color: #f5f5f5; padding: 15px; border-radius: 5px;">
                <strong>Goal:</strong> {goal_title}<br>
                <strong>Milestone:</strong> {milestone_title}
            </p>
            <p>This is great progress! Keep up the momentum and continue working towards your goal.</p>
            
            <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
            <p style="font-size: 12px; color: #999;">
                Mental Health Tracker Team
            </p>
        </div>
    </body>
</html>
        """
        
        return EmailNotification.send_email(user_email, subject, body, html_body)
    
    @staticmethod
    def send_journal_prompt_email(user_email: str, user_name: str, prompt: str) -> bool:
        """Send a daily journaling prompt email."""
        subject = "📝 Daily Journal Prompt"
        body = f"""
Hi {user_name},

Here's your daily journal prompt:

"{prompt}"

Take some time today to reflect on this question and write about it in your journal.
Writing is a powerful tool for self-discovery and emotional processing.

Best regards,
Mental Health Tracker Team
        """
        
        html_body = f"""
<html>
    <body style="font-family: Arial, sans-serif; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #4ECDC4;">📝 Daily Journal Prompt</h2>
            <p>Hi {user_name},</p>
            <p>Here's your daily journal prompt:</p>
            <p style="background-color: #fff8f0; padding: 20px; border-left: 4px solid #FFE66D; 
                      border-radius: 5px; font-style: italic; font-size: 16px;">
                "{prompt}"
            </p>
            <p>Take some time today to reflect on this question and write about it in your journal.
            Writing is a powerful tool for self-discovery and emotional processing.</p>
            
            <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
            <p style="font-size: 12px; color: #999;">
                Mental Health Tracker Team
            </p>
        </div>
    </body>
</html>
        """
        
        return EmailNotification.send_email(user_email, subject, body, html_body)
    
    @staticmethod
    def send_trigger_alert_email(user_email: str, user_name: str, trigger_name: str) -> bool:
        """Send an alert when a trigger is identified."""
        subject = f"⚠️ Trigger Alert: {trigger_name}"
        body = f"""
Hi {user_name},

We noticed you've identified a trigger: {trigger_name}

This is an important discovery about yourself. Understanding your triggers is a key part 
of managing your mental health.

Consider:
- What situations involve this trigger?
- How does it affect you?
- What coping strategies work best?

You can log more details about this trigger in your dashboard.

Best regards,
Mental Health Tracker Team
        """
        
        html_body = f"""
<html>
    <body style="font-family: Arial, sans-serif; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #FF6B6B;">⚠️ Trigger Alert: {trigger_name}</h2>
            <p>Hi {user_name},</p>
            <p>We noticed you've identified a trigger: <strong>{trigger_name}</strong></p>
            <p>This is an important discovery about yourself. Understanding your triggers is a key part 
            of managing your mental health.</p>
            
            <h3>Consider:</h3>
            <ul>
                <li>What situations involve this trigger?</li>
                <li>How does it affect you?</li>
                <li>What coping strategies work best?</li>
            </ul>
            
            <p>You can log more details about this trigger in your dashboard.</p>
            
            <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
            <p style="font-size: 12px; color: #999;">
                Mental Health Tracker Team
            </p>
        </div>
    </body>
</html>
        """
        
        return EmailNotification.send_email(user_email, subject, body, html_body)
    
    @staticmethod
    def send_weekly_summary_email(user_email: str, user_name: str, summary_data: Dict) -> bool:
        """Send a weekly summary email."""
        avg_stress = summary_data.get("average_stress", 0)
        mood_dist = summary_data.get("mood_distribution", {})
        entries = summary_data.get("total_entries", 0)
        
        mood_items = "\n".join([f"- {mood}: {count} times" for mood, count in mood_dist.items()])
        
        subject = "📊 Your Weekly Mental Health Summary"
        body = f"""
Hi {user_name},

Here's your mental health summary for this week:

Total Check-ins: {entries}
Average Stress Level: {avg_stress:.1f}/10

Mood Breakdown:
{mood_items}

Keep tracking and taking care of yourself!

Best regards,
Mental Health Tracker Team
        """
        
        html_body = f"""
<html>
    <body style="font-family: Arial, sans-serif; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #4ECDC4;">📊 Your Weekly Mental Health Summary</h2>
            <p>Hi {user_name},</p>
            
            <div style="background-color: #f5f5f5; padding: 20px; border-radius: 8px; margin: 20px 0;">
                <h3>📈 This Week's Stats</h3>
                <p><strong>Total Check-ins:</strong> {entries}</p>
                <p><strong>Average Stress Level:</strong> <span style="font-size: 24px; color: #FF6B6B;">{avg_stress:.1f}/10</span></p>
                
                <h3 style="margin-top: 20px;">😊 Mood Breakdown:</h3>
                <ul>
                    {mood_items}
                </ul>
            </div>
            
            <p>Great work tracking your mental health this week! Keep taking care of yourself.</p>
            
            <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
            <p style="font-size: 12px; color: #999;">
                Mental Health Tracker Team
            </p>
        </div>
    </body>
</html>
        """
        
        return EmailNotification.send_email(user_email, subject, body, html_body)
    
    @staticmethod
    def send_verification_email(user_email: str, verification_code: str) -> bool:
        """Send email verification code."""
        subject = "✉️ Verify Your Email Address"
        body = f"""
Hi,

Thank you for signing up for Mental Health Tracker!

To verify your email address, please use this code:

{verification_code}

This code expires in 24 hours.

Best regards,
Mental Health Tracker Team
        """
        
        html_body = f"""
<html>
    <body style="font-family: Arial, sans-serif; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #4ECDC4;">✉️ Verify Your Email Address</h2>
            <p>Thank you for signing up for Mental Health Tracker!</p>
            <p>To verify your email address, please use this code:</p>
            
            <div style="background-color: #f5f5f5; padding: 20px; border-radius: 8px; 
                        text-align: center; margin: 20px 0;">
                <p style="font-size: 32px; font-weight: bold; color: #4ECDC4; letter-spacing: 2px;">
                    {verification_code}
                </p>
            </div>
            
            <p style="color: #999; font-size: 12px;">This code expires in 24 hours.</p>
            
            <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
            <p style="font-size: 12px; color: #999;">
                Mental Health Tracker Team
            </p>
        </div>
    </body>
</html>
        """
        
        return EmailNotification.send_email(user_email, subject, body, html_body)
    
    @staticmethod
    def send_password_reset_email(user_email: str, reset_token: str) -> bool:
        """Send password reset email."""
        reset_link = f"{settings.CORS_ORIGINS[0]}/reset-password?token={reset_token}"
        
        subject = "🔐 Reset Your Password"
        body = f"""
Hi,

We received a request to reset your password. Click the link below to reset it:

{reset_link}

This link expires in 1 hour.

If you didn't request this, you can ignore this email.

Best regards,
Mental Health Tracker Team
        """
        
        html_body = f"""
<html>
    <body style="font-family: Arial, sans-serif; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #4ECDC4;">🔐 Reset Your Password</h2>
            <p>We received a request to reset your password.</p>
            
            <p style="margin-top: 30px; text-align: center;">
                <a href="{reset_link}" 
                   style="background-color: #4ECDC4; color: white; padding: 12px 30px; 
                          text-decoration: none; border-radius: 5px; display: inline-block;">
                    Reset Password
                </a>
            </p>
            
            <p style="color: #999; font-size: 12px; text-align: center;">
                This link expires in 1 hour.
            </p>
            
            <p style="color: #999; font-size: 12px;">
                If you didn't request this, you can ignore this email.
            </p>
            
            <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
            <p style="font-size: 12px; color: #999;">
                Mental Health Tracker Team
            </p>
        </div>
    </body>
</html>
        """
        
        return EmailNotification.send_email(user_email, subject, body, html_body)


class PushNotification:
    """Handle push notifications."""
    
    @staticmethod
    def send_push_notification(user_id: int, title: str, body: str, data: Dict = None) -> bool:
        """
        Send a push notification.
        
        Args:
            user_id: ID of the user
            title: Notification title
            body: Notification body
            data: Additional data
        
        Returns:
            True if sent successfully
        """
        try:
            # This would integrate with a service like Firebase Cloud Messaging
            # For now, we'll just log it
            logger.info(f"Push notification sent to user {user_id}: {title}")
            return True
        except Exception as e:
            logger.error(f"Failed to send push notification: {str(e)}")
            return False
    
    @staticmethod
    def send_reminder_push(user_id: int, reminder_title: str) -> bool:
        """Send a reminder push notification."""
        return PushNotification.send_push_notification(
            user_id,
            "🔔 Reminder",
            reminder_title,
            {"type": "reminder"}
        )
    
    @staticmethod
    def send_check_in_push(user_id: int) -> bool:
        """Send a check-in push notification."""
        return PushNotification.send_push_notification(
            user_id,
            "💙 Time for a Check-in",
            "How are you feeling today?",
            {"type": "check_in"}
        )


class SMSNotification:
    """Handle SMS notifications."""
    
    @staticmethod
    def send_sms(phone_number: str, message: str) -> bool:
        """
        Send an SMS notification.
        
        Args:
            phone_number: Phone number to send to
            message: Message text
        
        Returns:
            True if sent successfully
        """
        try:
            # This would integrate with a service like Twilio
            # For now, we'll just log it
            logger.info(f"SMS sent to {phone_number}: {message}")
            return True
        except Exception as e:
            logger.error(f"Failed to send SMS: {str(e)}")
            return False
    
    @staticmethod
    def send_reminder_sms(phone_number: str, reminder_title: str) -> bool:
        """Send a reminder SMS."""
        message = f"🔔 Reminder: {reminder_title}"
        return SMSNotification.send_sms(phone_number, message)


class InAppNotification:
    """Handle in-app notifications."""
    
    @staticmethod
    def create_notification(user_id: int, title: str, message: str, 
                           notification_type: str = "info") -> Dict:
        """
        Create an in-app notification.
        
        Args:
            user_id: ID of the user
            title: Notification title
            message: Notification message
            notification_type: Type of notification (info, warning, success, error)
        
        Returns:
            Dictionary with notification data
        """
        return {
            "user_id": user_id,
            "title": title,
            "message": message,
            "type": notification_type,
            "created_at": datetime.utcnow(),
            "read": False
        }


class NotificationManager:
    """Central notification manager."""
    
    @staticmethod
    def send_notification(
        user_email: str,
        user_id: int,
        notification_type: str,
        method: str = "email",
        **kwargs
    ) -> bool:
        """
        Send a notification through specified method.
        
        Args:
            user_email: User's email
            user_id: User's ID
            notification_type: Type of notification to send
            method: Delivery method (email, push, sms, in_app)
            **kwargs: Additional parameters based on notification type
        
        Returns:
            True if sent successfully
        """
        try:
            if method == "email":
                if notification_type == "reminder":
                    return EmailNotification.send_reminder_email(
                        user_email,
                        kwargs.get("reminder_title", ""),
                        kwargs.get("reminder_description", "")
                    )
                elif notification_type == "wellness_check":
                    return EmailNotification.send_wellness_check_email(
                        user_email,
                        kwargs.get("user_name", "User")
                    )
                elif notification_type == "goal_milestone":
                    return EmailNotification.send_goal_milestone_email(
                        user_email,
                        kwargs.get("user_name", "User"),
                        kwargs.get("goal_title", ""),
                        kwargs.get("milestone_title", "")
                    )
                elif notification_type == "journal_prompt":
                    return EmailNotification.send_journal_prompt_email(
                        user_email,
                        kwargs.get("user_name", "User"),
                        kwargs.get("prompt", "")
                    )
                elif notification_type == "trigger_alert":
                    return EmailNotification.send_trigger_alert_email(
                        user_email,
                        kwargs.get("user_name", "User"),
                        kwargs.get("trigger_name", "")
                    )
                elif notification_type == "weekly_summary":
                    return EmailNotification.send_weekly_summary_email(
                        user_email,
                        kwargs.get("user_name", "User"),
                        kwargs.get("summary_data", {})
                    )
                
            elif method == "push":
                if notification_type == "reminder":
                    return PushNotification.send_reminder_push(
                        user_id,
                        kwargs.get("reminder_title", "")
                    )
                elif notification_type == "wellness_check":
                    return PushNotification.send_check_in_push(user_id)
            
            elif method == "sms":
                if notification_type == "reminder":
                    return SMSNotification.send_reminder_sms(
                        kwargs.get("phone_number", ""),
                        kwargs.get("reminder_title", "")
                    )
            
            elif method == "in_app":
                return bool(InAppNotification.create_notification(
                    user_id,
                    kwargs.get("title", ""),
                    kwargs.get("message", ""),
                    kwargs.get("type", "info")
                ))
            
            return False
        except Exception as e:
            logger.error(f"Failed to send notification: {str(e)}")
            return False


# Create singleton instance
notification_manager = NotificationManager()