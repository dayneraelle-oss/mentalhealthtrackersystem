from typing import List, Dict, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from pydantic import BaseModel


class InterventionBase(BaseModel):
    """Base intervention model."""
    title: str
    description: str
    category: str
    duration_minutes: int
    difficulty_level: str  # easy, medium, hard
    steps: List[str]


class Intervention:
    """Intervention/Coping Strategy Service."""
    
    # Default interventions database
    INTERVENTIONS_DB = [
        {
            "id": 1,
            "title": "🧘 4-7-8 Breathing Exercise",
            "description": "A powerful breathing technique to calm your nervous system",
            "category": "breathing",
            "duration_minutes": 5,
            "difficulty_level": "easy",
            "steps": [
                "Find a comfortable seated position",
                "Exhale completely through your mouth",
                "Close your mouth and inhale through your nose for a count of 4",
                "Hold your breath for a count of 7",
                "Exhale completely through your mouth for a count of 8",
                "Repeat 4 times"
            ],
            "benefits": ["Reduces anxiety", "Improves focus", "Lowers blood pressure"],
            "best_for": ["anxiety", "stress", "sleep"]
        },
        {
            "id": 2,
            "title": "🌍 5-4-3-2-1 Grounding Technique",
            "description": "Bring yourself back to the present moment using your senses",
            "category": "grounding",
            "duration_minutes": 5,
            "difficulty_level": "easy",
            "steps": [
                "Identify 5 things you can see",
                "Identify 4 things you can physically touch",
                "Identify 3 things you can hear",
                "Identify 2 things you can smell",
                "Identify 1 thing you can taste"
            ],
            "benefits": ["Reduces panic", "Increases present awareness", "Calms racing thoughts"],
            "best_for": ["panic", "anxiety", "dissociation"]
        },
        {
            "id": 3,
            "title": "💪 Progressive Muscle Relaxation",
            "description": "Systematically tense and relax muscle groups",
            "category": "relaxation",
            "duration_minutes": 15,
            "difficulty_level": "easy",
            "steps": [
                "Find a comfortable position",
                "Start with your toes",
                "Tense each muscle group for 5 seconds",
                "Release and notice the difference",
                "Move progressively up through your body",
                "End with your head and face muscles"
            ],
            "benefits": ["Reduces muscle tension", "Promotes relaxation", "Improves body awareness"],
            "best_for": ["tension", "stress", "insomnia"]
        },
        {
            "id": 4,
            "title": "🎵 Mindfulness Meditation",
            "description": "Focus on the present moment without judgment",
            "category": "meditation",
            "duration_minutes": 20,
            "difficulty_level": "medium",
            "steps": [
                "Find a quiet, comfortable space",
                "Sit with good posture",
                "Close your eyes or maintain soft focus",
                "Focus on your natural breathing",
                "When your mind wanders, gently bring it back",
                "Continue for 10-20 minutes"
            ],
            "benefits": ["Reduces stress", "Improves focus", "Increases self-awareness"],
            "best_for": ["stress", "anxiety", "depression"]
        },
        {
            "id": 5,
            "title": "🚶 Walking Meditation",
            "description": "Combine mindfulness with gentle physical activity",
            "category": "movement",
            "duration_minutes": 10,
            "difficulty_level": "easy",
            "steps": [
                "Choose a quiet place to walk",
                "Walk slowly and deliberately",
                "Pay attention to each step",
                "Notice the sensation of your feet on the ground",
                "Be aware of your surroundings",
                "Focus on your breathing while walking"
            ],
            "benefits": ["Reduces stress", "Improves mood", "Gentle exercise"],
            "best_for": ["stress", "anxiety", "mood"]
        },
        {
            "id": 6,
            "title": "🎨 Creative Expression",
            "description": "Express feelings through art, writing, or music",
            "category": "creative",
            "duration_minutes": 30,
            "difficulty_level": "easy",
            "steps": [
                "Choose your medium (drawing, writing, music, etc.)",
                "Let go of perfectionism",
                "Express your feelings freely",
                "Don't worry about the final product",
                "Focus on the process, not the outcome",
                "Take a moment to reflect when done"
            ],
            "benefits": ["Emotional release", "Self-expression", "Stress relief"],
            "best_for": ["anger", "sadness", "stress"]
        },
        {
            "id": 7,
            "title": "💭 Cognitive Restructuring",
            "description": "Challenge and reframe negative thoughts",
            "category": "cognitive",
            "duration_minutes": 10,
            "difficulty_level": "medium",
            "steps": [
                "Identify the negative thought",
                "Write it down",
                "Question its validity",
                "Look for evidence for and against it",
                "Develop a more balanced thought",
                "Practice the new thought"
            ],
            "benefits": ["Reduces negative thinking", "Improves mood", "Builds resilience"],
            "best_for": ["anxiety", "depression", "overwhelm"]
        },
        {
            "id": 8,
            "title": "🌿 Nature Connection",
            "description": "Spend time in nature for mental health benefits",
            "category": "nature",
            "duration_minutes": 20,
            "difficulty_level": "easy",
            "steps": [
                "Go outside to a natural area",
                "Notice the sights, sounds, and smells",
                "Feel the textures around you",
                "Observe plants, animals, and weather",
                "Take deep breaths of fresh air",
                "Notice how you feel"
            ],
            "benefits": ["Reduces stress", "Improves mood", "Increases calm"],
            "best_for": ["stress", "anxiety", "depression"]
        },
        {
            "id": 9,
            "title": "🤝 Social Connection",
            "description": "Reach out and connect with others",
            "category": "social",
            "duration_minutes": 15,
            "difficulty_level": "medium",
            "steps": [
                "Identify someone you trust",
                "Reach out by call, text, or in person",
                "Share what you're feeling",
                "Listen to their response",
                "Spend quality time together",
                "Feel the support of connection"
            ],
            "benefits": ["Reduces isolation", "Provides support", "Improves mood"],
            "best_for": ["loneliness", "depression", "anxiety"]
        },
        {
            "id": 10,
            "title": "🎯 Goal Setting & Planning",
            "description": "Break large problems into manageable steps",
            "category": "planning",
            "duration_minutes": 15,
            "difficulty_level": "medium",
            "steps": [
                "Identify what's overwhelming you",
                "Break it into smaller, manageable steps",
                "Write down each step",
                "Prioritize the steps",
                "Create a timeline",
                "Take the first step"
            ],
            "benefits": ["Reduces overwhelm", "Increases control", "Improves focus"],
            "best_for": ["overwhelm", "anxiety", "depression"]
        }
    ]
    
    @classmethod
    def get_all_interventions(cls) -> List[Dict]:
        """Get all available interventions."""
        return cls.INTERVENTIONS_DB
    
    @classmethod
    def get_intervention_by_id(cls, intervention_id: int) -> Optional[Dict]:
        """Get a specific intervention by ID."""
        for intervention in cls.INTERVENTIONS_DB:
            if intervention["id"] == intervention_id:
                return intervention
        return None
    
    @classmethod
    def get_interventions_by_category(cls, category: str) -> List[Dict]:
        """Get interventions by category."""
        return [i for i in cls.INTERVENTIONS_DB if i["category"] == category]
    
    @classmethod
    def get_interventions_for_emotion(cls, emotion: str) -> List[Dict]:
        """Get recommended interventions for a specific emotion."""
        emotion_lower = emotion.lower()
        recommended = []
        for intervention in cls.INTERVENTIONS_DB:
            if emotion_lower in [e.lower() for e in intervention.get("best_for", [])]:
                recommended.append(intervention)
        return recommended
    
    @classmethod
    def get_quick_interventions(cls, max_duration: int = 10) -> List[Dict]:
        """Get interventions that can be done quickly."""
        return [i for i in cls.INTERVENTIONS_DB if i["duration_minutes"] <= max_duration]
    
    @classmethod
    def get_easy_interventions(cls) -> List[Dict]:
        """Get easy difficulty interventions."""
        return [i for i in cls.INTERVENTIONS_DB if i["difficulty_level"] == "easy"]
    
    @classmethod
    def log_intervention_session(cls, user_id: int, intervention_id: int,
                                duration: int, effectiveness: int, db: Session) -> Dict:
        """
        Log an intervention session for a user.
        
        Args:
            user_id: ID of the user
            intervention_id: ID of the intervention
            duration: How long the session was
            effectiveness: How effective it was (1-10)
            db: Database session
        
        Returns:
            Session log data
        """
        intervention = cls.get_intervention_by_id(intervention_id)
        if not intervention:
            return None
        
        session_log = {
            "user_id": user_id,
            "intervention_id": intervention_id,
            "intervention_title": intervention["title"],
            "duration": duration,
            "effectiveness": effectiveness,
            "timestamp": datetime.utcnow(),
            "feedback": "Session completed"
        }
        
        # In a real app, you would save this to the database
        # For now, we return the log
        return session_log
    
    @classmethod
    def get_recommendations(cls, emotions: List[str], time_available: int = None) -> List[Dict]:
        """
        Get recommended interventions based on emotions and available time.
        
        Args:
            emotions: List of emotions the user is experiencing
            time_available: Minutes available to do an intervention
        
        Returns:
            List of recommended interventions
        """
        recommendations = []
        
        # Get interventions for each emotion
        for emotion in emotions:
            recommendations.extend(cls.get_interventions_for_emotion(emotion))
        
        # Remove duplicates
        seen = set()
        unique_recommendations = []
        for rec in recommendations:
            if rec["id"] not in seen:
                unique_recommendations.append(rec)
                seen.add(rec["id"])
        
        # Filter by available time
        if time_available:
            unique_recommendations = [
                r for r in unique_recommendations
                if r["duration_minutes"] <= time_available
            ]
        
        # Sort by difficulty level (easy first)
        difficulty_order = {"easy": 0, "medium": 1, "hard": 2}
        unique_recommendations.sort(
            key=lambda x: difficulty_order.get(x["difficulty_level"], 2)
        )
        
        return unique_recommendations


# Create singleton instance
intervention_service = Intervention()