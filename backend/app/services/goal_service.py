from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from app.models.goals import Goal, GoalMilestone, GoalStatus, GoalCategory
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple


class GoalService:
    """Service for goal-related operations."""
    
    @staticmethod
    def create_goal(user_id: int, title: str, description: str, category: GoalCategory,
                   target_date: datetime, db: Session) -> Goal:
        """
        Create a new goal for a user.
        
        Args:
            user_id: ID of the user
            title: Goal title
            description: Goal description
            category: Goal category
            target_date: Target completion date
            db: Database session
        
        Returns:
            Created goal
        """
        goal = Goal(
            user_id=user_id,
            title=title,
            description=description,
            category=category,
            target_date=target_date,
            start_date=datetime.utcnow(),
            status=GoalStatus.NOT_STARTED
        )
        db.add(goal)
        db.commit()
        db.refresh(goal)
        return goal
    
    @staticmethod
    def get_user_goals(user_id: int, db: Session, status: Optional[str] = None) -> List[Goal]:
        """
        Get all goals for a user, optionally filtered by status.
        
        Args:
            user_id: ID of the user
            db: Database session
            status: Goal status to filter by
        
        Returns:
            List of goals
        """
        query = db.query(Goal).filter(Goal.user_id == user_id)
        if status:
            query = query.filter(Goal.status == status)
        return query.order_by(Goal.created_at.desc()).all()
    
    @staticmethod
    def get_active_goals(user_id: int, db: Session) -> List[Goal]:
        """Get all active goals for a user."""
        return db.query(Goal).filter(
            Goal.user_id == user_id,
            Goal.status == GoalStatus.IN_PROGRESS
        ).order_by(Goal.priority).all()
    
    @staticmethod
    def get_completed_goals(user_id: int, db: Session) -> List[Goal]:
        """Get all completed goals for a user."""
        return db.query(Goal).filter(
            Goal.user_id == user_id,
            Goal.status == GoalStatus.COMPLETED
        ).order_by(Goal.completed_date.desc()).all()
    
    @staticmethod
    def update_goal_progress(goal_id: int, progress: int, db: Session) -> Goal:
        """
        Update goal progress percentage.
        
        Args:
            goal_id: ID of the goal
            progress: Progress percentage (0-100)
            db: Database session
        
        Returns:
            Updated goal
        """
        goal = db.query(Goal).filter(Goal.id == goal_id).first()
        if not goal:
            return None
        
        goal.progress = max(0, min(100, progress))
        
        # Auto-complete if progress reaches 100%
        if progress >= 100 and goal.status != GoalStatus.COMPLETED:
            goal.status = GoalStatus.COMPLETED
            goal.completed_date = datetime.utcnow()
        elif progress < 100 and goal.status == GoalStatus.NOT_STARTED:
            goal.status = GoalStatus.IN_PROGRESS
        
        goal.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(goal)
        return goal
    
    @staticmethod
    def complete_goal(goal_id: int, db: Session) -> Goal:
        """
        Mark a goal as completed.
        
        Args:
            goal_id: ID of the goal
            db: Database session
        
        Returns:
            Updated goal
        """
        goal = db.query(Goal).filter(Goal.id == goal_id).first()
        if not goal:
            return None
        
        goal.status = GoalStatus.COMPLETED
        goal.progress = 100
        goal.completed_date = datetime.utcnow()
        goal.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(goal)
        return goal
    
    @staticmethod
    def abandon_goal(goal_id: int, db: Session) -> Goal:
        """
        Mark a goal as abandoned.
        
        Args:
            goal_id: ID of the goal
            db: Database session
        
        Returns:
            Updated goal
        """
        goal = db.query(Goal).filter(Goal.id == goal_id).first()
        if not goal:
            return None
        
        goal.status = GoalStatus.ABANDONED
        goal.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(goal)
        return goal
    
    @staticmethod
    def get_goal_statistics(user_id: int, db: Session) -> Dict:
        """
        Get goal statistics for a user.
        
        Args:
            user_id: ID of the user
            db: Database session
        
        Returns:
            Dictionary with goal statistics
        """
        goals = db.query(Goal).filter(Goal.user_id == user_id).all()
        completed = db.query(Goal).filter(
            Goal.user_id == user_id,
            Goal.status == GoalStatus.COMPLETED
        ).all()
        active = db.query(Goal).filter(
            Goal.user_id == user_id,
            Goal.status == GoalStatus.IN_PROGRESS
        ).all()
        
        total_goals = len(goals)
        completion_rate = (len(completed) / total_goals * 100) if total_goals > 0 else 0
        average_progress = (sum([g.progress for g in goals]) / total_goals) if total_goals > 0 else 0
        
        # Group by category
        category_stats = {}
        for goal in goals:
            cat = goal.category.value if hasattr(goal.category, "value") else str(goal.category)
            if cat not in category_stats:
                category_stats[cat] = {"total": 0, "completed": 0}
            category_stats[cat]["total"] += 1
            if goal.status == GoalStatus.COMPLETED:
                category_stats[cat]["completed"] += 1
        
        return {
            "total_goals": total_goals,
            "completed_goals": len(completed),
            "active_goals": len(active),
            "completion_rate": round(completion_rate, 2),
            "average_progress": round(average_progress, 2),
            "category_breakdown": category_stats
        }
    
    @staticmethod
    def add_milestone(goal_id: int, title: str, description: str,
                     target_date: Optional[datetime], db: Session) -> GoalMilestone:
        """
        Add a milestone to a goal.
        
        Args:
            goal_id: ID of the goal
            title: Milestone title
            description: Milestone description
            target_date: Target completion date
            db: Database session
        
        Returns:
            Created milestone
        """
        milestone = GoalMilestone(
            goal_id=goal_id,
            title=title,
            description=description,
            target_date=target_date,
            order=db.query(func.max(GoalMilestone.order)).filter(
                GoalMilestone.goal_id == goal_id
            ).scalar() or 0 + 1
        )
        db.add(milestone)
        db.commit()
        db.refresh(milestone)
        return milestone
    
    @staticmethod
    def complete_milestone(milestone_id: int, db: Session) -> GoalMilestone:
        """
        Mark a milestone as completed.
        
        Args:
            milestone_id: ID of the milestone
            db: Database session
        
        Returns:
            Updated milestone
        """
        milestone = db.query(GoalMilestone).filter(GoalMilestone.id == milestone_id).first()
        if not milestone:
            return None
        
        milestone.is_completed = True
        milestone.completed_date = datetime.utcnow()
        milestone.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(milestone)
        return milestone
    
    @staticmethod
    def get_goal_milestones(goal_id: int, db: Session) -> List[GoalMilestone]:
        """Get all milestones for a goal."""
        return db.query(GoalMilestone).filter(
            GoalMilestone.goal_id == goal_id
        ).order_by(GoalMilestone.order).all()
    
    @staticmethod
    def get_overdue_goals(user_id: int, db: Session) -> List[Goal]:
        """Get goals that are overdue."""
        now = datetime.utcnow()
        return db.query(Goal).filter(
            Goal.user_id == user_id,
            Goal.target_date < now,
            Goal.status != GoalStatus.COMPLETED,
            Goal.status != GoalStatus.ABANDONED
        ).order_by(Goal.target_date).all()
    
    @staticmethod
    def get_upcoming_goals(user_id: int, days: int, db: Session) -> List[Goal]:
        """Get goals with target dates in the next N days."""
        now = datetime.utcnow()
        future = now + timedelta(days=days)
        return db.query(Goal).filter(
            Goal.user_id == user_id,
            Goal.target_date >= now,
            Goal.target_date <= future,
            Goal.status != GoalStatus.COMPLETED,
            Goal.status != GoalStatus.ABANDONED
        ).order_by(Goal.target_date).all()
    
    @staticmethod
    def get_goals_by_category(user_id: int, category: GoalCategory, db: Session) -> List[Goal]:
        """Get all goals in a specific category."""
        return db.query(Goal).filter(
            Goal.user_id == user_id,
            Goal.category == category
        ).order_by(Goal.priority).all()
    
    @staticmethod
    def calculate_completion_time(goal_id: int, db: Session) -> Optional[int]:
        """
        Calculate how many days it took to complete a goal.
        
        Args:
            goal_id: ID of the goal
            db: Database session
        
        Returns:
            Number of days to complete, or None if not completed
        """
        goal = db.query(Goal).filter(Goal.id == goal_id).first()
        if not goal or goal.status != GoalStatus.COMPLETED:
            return None
        
        if goal.start_date and goal.completed_date:
            return (goal.completed_date - goal.start_date).days
        return None


# Create singleton instance
goal_service = GoalService()
