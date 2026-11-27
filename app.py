"""
Diné Philosophy 6-Week Student Research Engine
===============================================
This script models a student's 6-week academic research journey using the four pillars:
  1. Nitsáhákees (East / Thinking)     - Formulate research questions and conceptualize focus for the week.
  2. Nahat'á      (South / Planning)    - Design reading lists, experiments, and study schedules.
  3. Iiná         (West / Implementation)- Conduct reading, lab work, interviews, and note synthesis.
  4. Siihasin     (North / Reflection)   - Assess understanding, identify knowledge gaps, and gauge paper readiness.

The cycle repeats weekly over 6 weeks. Accumulated knowledge and reflection feed into subsequent weeks 
until the readiness threshold required to write a research paper is achieved (Hózhó / Academic Harmony).
"""

import time
import random
from typing import Dict, List, Any, Tuple


class StudentResearchJourney:
    """
    Simulates a 6-week research project guided by the Diné cyclical learning philosophy.
    """

    WEEKLY_THEMES = {
        1: "Literature Review & Problem Framing",
        2: "Theoretical Framework & Hypothesis Generation",
        3: "Data Collection & Empirical Investigation",
        4: "Data Analysis & Results Interpretation",
        5: "Addressing Knowledge Gaps & Peer Critique",
        6: "Synthesis, Argument Construction & Outline Finalization"
    }

    def __init__(self, student_name: str, paper_topic: str, target_readiness: float = 85.0):
        self.student_name = student_name
        self.paper_topic = paper_topic
        self.target_readiness = target_readiness
        
        self.current_week = 0
        self.accumulated_knowledge = 0.0
        self.knowledge_gaps: List[str] = []
        self.weekly_insights: List[str] = []
        self.ready_to_write = False

    def run_six_week_journey(self) -> None:
        """Executes the 6-week cyclical process."""
        print("=" * 65)
        print(f" STUDENT RESEARCH JOURNEY: {self.student_name.upper()}")
        print(f" Topic: '{self.paper_topic}'")
        print(f" Goal: Reach {self.target_readiness}% Knowledge Readiness to Write Paper")
        print("=" * 65)

        for week in range(1, 7):
            self.current_week = week
            theme = self.WEEKLY_THEMES.get(week, "Independent Research")
            
            print(f"\n=================== WEEK {week}: {theme.upper()} ===================")

            # Phase 1: Nitsáhákees (Thinking)
            research_question, focus_topics = self._nitsahakees_thinking(theme)

            # Phase 2: Nahat'á (Planning)
            study_plan = self._nahata_planning(focus_topics)

            # Phase 3: Iiná (Implementing)
            weekly_gain = self._iina_implementing(study_plan)

            # Phase 4: Siihasin (Reflection)
            self.ready_to_write = self._siihasin_reflection(weekly_gain)

            time.sleep(0.4)

            if self.ready_to_write:
                print(f"\n Threshold reached at Week {week}! Knowledge base is sufficient.")
                break

        self._print_final_assessment()

    def _nitsahakees_thinking(self, theme: str) -> Tuple[str, List[str]]:
        """
        Phase 1: Nitsáhákees (East - Thinking & Conceptualization)
        Refines the central question for the week based on past insights and current theme.
        """
        print("\n--- [EAST: NITSÁHÁKEES - THINKING & QUESTIONING] ---")
        
        if self.current_week == 1:
            question = f"What are the foundational theories behind {self.paper_topic}?"
            focus_topics = ["Historical Context", "Core Definitions", "Key Authors"]
        else:
            last_gap = self.knowledge_gaps[-1] if self.knowledge_gaps else "general depth"
            question = f"How do I resolve '{last_gap}' within the context of {theme}?"
            focus_topics = [f"Deep dive: {theme}", "Method Alignment", "Evidence Verification"]

        print(f"  • Central Inquiry: {question}")
        print(f"  • Focus Areas: {', '.join(focus_topics)}")
        return question, focus_topics

    def _nahata_planning(self, focus_topics: List[str]) -> List[Dict[str, Any]]:
        """
        Phase 2: Nahat'á (South - Planning & Strategy)
        Maps out concrete academic tasks (readings, lab work, notes) for the week.
        """
        print("\n--- [SOUTH: NAHAT'Á - PLANNING & STRATEGY] ---")
        
        plan = []
        for idx, topic in enumerate(focus_topics, 1):
            task = {
                "task_id": idx,
                "activity": f"Analyze 3 key papers on '{topic}'",
                "estimated_knowledge_val": random.uniform(4.5, 7.5)
            }
            plan.append(task)
            print(f"  • Task {idx}: {task['activity']} (Target Value: +{task['estimated_knowledge_val']:.1f} pts)")
        
        return plan

    def _iina_implementing(self, study_plan: List[Dict[str, Any]]) -> float:
        """
        Phase 3: Iiná (West - Implementation & Active Study)
        Student conducts the research, processes readings, and builds understanding.
        """
        print("\n--- [WEST: IINÁ - DOING & STUDYING] ---")
        
        total_gained_this_week = 0.0
        for task in study_plan:
            # Comprehension efficiency improves with each passing week, with realistic daily variance
            comprehension_factor = 0.80 + (self.current_week * 0.03)
            actual_gain = task["estimated_knowledge_val"] * comprehension_factor * random.uniform(0.75, 1.25)
            total_gained_this_week += actual_gain
            
            print(f"  • Executed Task {task['task_id']}: Completed reading & annotations. (Knowledge Gained: +{actual_gain:.1f})")
        
        return total_gained_this_week

    def _siihasin_reflection(self, weekly_gain: float) -> bool:
        """
        Phase 4: Siihasin (North - Reflection & Knowledge Assurance)
        Evaluates cumulative understanding, identifies remaining gaps, and checks paper readiness.
        """
        print("\n--- [NORTH: SIIHASIN - REFLECTION & EVALUATION] ---")
        
        self.accumulated_knowledge += weekly_gain
        print(f"  • Week {self.current_week} Knowledge Contribution : +{weekly_gain:.1f} pts")
        print(f"  • Total Accumulated Knowledge Base   : {self.accumulated_knowledge:.1f} / {self.target_readiness:.1f} pts")

        # Evaluate if student has enough mastery to begin writing
        if self.accumulated_knowledge >= self.target_readiness:
            print("  • Harmony Status: HÓZHÓ (Full Academic Readiness Achieved)")
            print("  • Reflection Outcome: Student possesses sufficient depth to author a high-quality paper.")
            self.weekly_insights.append(f"Week {self.current_week}: Mastery achieved. Thesis statement fully supported.")
            return True
        else:
            # Identify specific gap to resolve in next week's Nitsáhákees
            gap = f"Need deeper evidence for Week {self.current_week + 1} topics"
            self.knowledge_gaps.append(gap)
            print("  • Harmony Status: HÓCHXÓ / IN PROGRESS (Knowledge base developing)")
            print(f"  • Identified Knowledge Gap to Carry Forward: '{gap}'")
            self.weekly_insights.append(f"Week {self.current_week}: Gained a strong foundation, but more review is needed.")
            return False

    def _print_final_assessment(self) -> None:
        """Prints the final summary after 6 weeks or upon reaching target readiness."""
        print("\n" + "=" * 65)
        print("             6-WEEK RESEARCH KNOWLEDGE SUMMARY REPORT             ")
        print("=" * 65)
        print(f"  Student Name           : {self.student_name}")
        print(f"  Research Topic         : {self.paper_topic}")
        print(f"  Duration               : {self.current_week} Weeks Completed")
        print(f"  Final Knowledge Score  : {self.accumulated_knowledge:.1f}% / {self.target_readiness}% Target")
        print(f"  Paper Writing Status   : {'READY TO WRITE RESEARCH PAPER' if self.ready_to_write else 'REQUIRES ADDITIONAL STUDY'}")
        
        print("\n  Weekly Reflection Insights:")
        for idx, insight in enumerate(self.weekly_insights, 1):
            print(f"    Week {idx}: {insight}")
        print("=" * 65 + "\n")


# --- Execution Demonstration ---
if __name__ == "__main__":
    # Simulate a student preparing a 6-week research project on Renewable Energy Integration
    student_journey = StudentResearchJourney(
        student_name="Aria Begay",
        paper_topic="Microgrid Resiliency in Rural Southwestern Communities",
        target_readiness=90.0
    )

    # Run the 6-week cyclical process
    student_journey.run_six_week_journey()
    