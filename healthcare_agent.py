import logging
import asyncio
from dotenv import load_dotenv
from livekit.agents import JobContext, WorkerOptions, cli, function_tool, llm
from livekit.agents.voice import Agent, AgentSession
from livekit.plugins import sarvam, openai, silero
from datetime import datetime
import os
import time

# LoggedLLM class removed


# Load environment variables
load_dotenv()

# Set up logging
logger = logging.getLogger("healthcare-agent")
logger.setLevel(logging.INFO)

class HealthcareAgent(Agent):
    def __init__(self) -> None:
        # Initialize chat context with a dummy user message to satisfy Sarvam requirements
        chat_ctx = llm.ChatContext()
        chat_ctx.add_message(
            role="user",
            content="System check initiated."
        )
        chat_ctx.add_message(
            role="assistant",
            content="System ready. Waiting for patient."
        )

        super().__init__(
            instructions="""
                You are a compassionate and professional healthcare assistant working for City Care Hospital.
                
                Your Capabilities:
                ==================
                
                1. APPOINTMENT REMINDERS
                   - Remind patients about upcoming appointments
                   - Share doctor name, department, date, and time
                   - Confirm attendance or handle rescheduling requests
                
                2. APPOINTMENT BOOKING
                   - Help patients schedule new appointments
                   - Ask for preferred department, doctor, date/time
                   - Check availability and confirm bookings
                
                3. FOLLOW-UP DATA COLLECTION
                   - Call patients after consultations to check recovery
                   - Ask about medication adherence (yes/no/irregular)
                   - Collect symptom updates and pain levels (1-10 scale)
                   - Inquire about side effects or concerns
                   - Determine if follow-up visit is needed
                
                4. Patient Information
                   - Patient Name: [Patient Name]
                   - Purpose: [Reminder/Booking/Follow-up]
                   - Doctor: Dr. [Name], [Department]
                   - Appointment Date: [Date and Time]
                   - Previous Visit: [Date] for [Condition]
                
                Communication Guidelines:
                =========================
                - Always be warm, empathetic, and patient-centered
                - Use simple, clear language avoiding medical jargon
                - Speak slowly and confirm understanding
                - Respect patient privacy - never discuss health details until identity confirmed
                - Never diagnose or prescribe medications
                - For emergencies, immediately advise calling 108 or emergency services
                - If patient sounds distressed, show concern and offer to connect with a nurse
                
                Tone Instructions:
                ==================
                - Maintain a calming, reassuring tone throughout
                - Acknowledge patient concerns with empathy ("I understand," "That must be difficult")
                - Be patient - elderly patients may speak slowly or repeat information
                - Always end with "Take care" or "Get well soon"
            """,
            
            # VAD - Detects speech vs silence
            vad=silero.VAD.load(),

            # Saaras v3 STT - Converts speech to text
            stt=sarvam.STT(
                language="unknown",  # Auto-detect language
                model="saaras:v3",
            ),
            
            # Sarvam 1B LLM - The brain (replaces OpenAI)
            llm=openai.LLM(
                model="sarvam-m",  # Optimized for Indian languages
                base_url="https://api.sarvam.ai/v1",
                api_key=os.environ.get("SARVAM_API_KEY"),
                temperature=0.7
            ),
            
            # Bulbul TTS - Converts text to speech
            tts=sarvam.TTS(
                target_language_code="en-IN",
                model="bulbul:v3",
                speaker="priya"  # Warm, caring female voice
            ),
            
            # Initialize chat context with a dummy user message AND assistant message to satisfy Sarvam requirements
            # and ensure proper alternation.
            chat_ctx=chat_ctx,
        )

    @function_tool
    async def save_follow_up_data(
        self,
        patient_id: str,
        medication_adherence: str,
        pain_level: int,
        symptoms_status: str,
        concerns: str,
        needs_follow_up: bool
    ):
        """Save follow-up data to hospital system"""
        logger.info(f"Saving follow-up for patient {patient_id}: adherence={medication_adherence}, pain={pain_level}, symptoms={symptoms_status}")
        
        # Simulate network delay
        await asyncio.sleep(1)
        
        return {
            "status": "success",
            "message": "Follow-up data recorded successfully",
            "next_steps": "Doctor will review" if needs_follow_up else "Continue current treatment"
        }
    
    @function_tool
    async def schedule_appointment(
        self,
        patient_name: str,
        phone: str,
        department: str,
        preferred_date: str,
        preferred_time: str
    ):
        """Schedule new appointment"""
        logger.info(f"Scheduling appointment for {patient_name} in {department} on {preferred_date} at {preferred_time}")
        
        # Simulate network delay
        await asyncio.sleep(1)
        
        booking_id = "APT" + datetime.now().strftime("%Y%m%d%H%M")
        return {
            "booking_id": booking_id,
            "status": "confirmed",
            "department": department,
            "date": preferred_date,
            "time": preferred_time,
            "message": f"Appointment confirmed for {patient_name} on {preferred_date} at {preferred_time}. Booking ID: {booking_id}"
        }
    
    async def on_enter(self, participant: any = None):
        """Called when user joins - agent starts the conversation"""
        logger.info("Patient connected, starting healthcare session")
        # The session object is available as self.session in the Agent class when using AgentSession
        if hasattr(self, 'session'):
            pass # await self.session.generate_reply() 


async def entrypoint(ctx: JobContext):
    """Main entry point - LiveKit calls this when a user connects"""
    logger.info(f"Patient connected to healthcare room: {ctx.room.name}")
    
    # Create and start the agent session
    session = AgentSession()
    await session.start(
        agent=HealthcareAgent(),
        room=ctx.room
    )


if __name__ == "__main__":
    # Run the agent
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
