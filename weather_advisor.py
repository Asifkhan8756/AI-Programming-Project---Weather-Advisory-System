"""
weather_advisor.py
Weather Advisory System:
- Rule definitions (IF conditions THEN conclusion)
- Forward chaining inference engine (batch style)
- Utilities to categorize facts and format output
"""

# Rule structure

class Rule:
    # Represents a single IF-THEN rule

    def __init__(self, name, conditions, conclusion):
        # name: e.g., "R1"
        # conditions: list of required facts
        # conclusion: the fact to add when conditions are met
        self.name = name
        self.conditions = conditions   # List of facts that must be true
        self.conclusion = conclusion   # Fact to add if conditions met

    def can_fire(self, facts):
        # Rule is applicable if ALL conditions are present in current fact set
        return all(condition in facts for condition in self.conditions)

    def __str__(self):
        # Helpful string representation (not required, but nice for debugging)
        return f"{self.name}: IF {' AND '.join(self.conditions)} THEN {self.conclusion}"


# Forward chaining inference engine (batch / iteration-based)

def forward_chain(rules, initial_facts, max_iterations=50):
    """
    Forward chaining (batch style):

    We maintain a working memory (facts set). Start with observed facts.
    In each iteration:
      1) Look at facts at the START of the iteration.
      2) Collect all rules that are applicable (can_fire) and add new conclusions.
      3) Add all new conclusions at once ("batch update").
      4) Repeat until no new facts can be added (fixed point).

    The function also records a trace so we can later print:
    - which rule fired
    - in which iteration
    - what fact was added
    """
    facts = set(initial_facts)  # working memory
    trace = []                 # explanation log

    for iteration in range(1, max_iterations + 1):

        # This list temporarily stores all new conclusions for this iteration.
        # Doing it this way prevents "chain reactions" inside the same iteration.
        to_add = []

        # Scan ALL rules and check which ones can fire
        for rule in rules:
            if rule.can_fire(facts) and rule.conclusion not in facts:
                to_add.append((rule.name, rule.conclusion))

        # If nothing new is added, we reached a fixed point -> stop
        if not to_add:
            break

        # Batch apply all new facts at once and record trace entries
        for rule_name, conclusion in to_add:
            facts.add(conclusion)
            trace.append({
                "iteration": iteration,
                "rule": rule_name,
                "added": conclusion
            })

    return facts, trace


# Knowledge base (10 rules organized into layers)

def get_weather_rules():
    """
    Returns list of weather advisory rules

    Organized conceptually in 3 layers:
    - Layer 1: classify weather from raw observations
    - Layer 2: give activity recommendations from classifications/observations
    - Layer 3: give safety warnings

    Note: forward_chain does not explicitly run "layer by layer";
    it scans all rules each iteration. The layered behavior emerges
    because layer-2/3 rules often depend on facts produced by layer-1.
    """
    rules = []

    # LAYER 1: Weather Classification

    rules.append(Rule(
        name="R1",
        conditions=["sunny", "warm_temperature"],
        conclusion="ideal_outdoor_conditions"
    ))

    rules.append(Rule(
        name="R2",
        conditions=["rainy", "cold_temperature"],
        conclusion="poor_outdoor_conditions"
    ))

    rules.append(Rule(
        name="R3",
        conditions=["stormy", "strong_wind"],
        conclusion="dangerous_conditions"
    ))

    # LAYER 2: Activity Recommendations 

    rules.append(Rule(
        name="R4",
        conditions=["ideal_outdoor_conditions", "daytime"],
        conclusion="recommend_outdoor_sports"
    ))

    rules.append(Rule(
        name="R5",
        conditions=["sunny", "hot_temperature"],
        conclusion="recommend_swimming"
    ))

    rules.append(Rule(
        name="R6",
        conditions=["poor_outdoor_conditions"],
        conclusion="recommend_indoor_activities"
    ))

    rules.append(Rule(
        name="R7",
        conditions=["snowy", "cold_temperature"],
        conclusion="recommend_winter_sports"
    ))

    # LAYER 3: Safety Warnings

    rules.append(Rule(
        name="R8",
        conditions=["dangerous_conditions"],
        conclusion="warning_stay_indoors"
    ))

    rules.append(Rule(
        name="R9",
        conditions=["hot_temperature", "sunny"],
        conclusion="warning_sunscreen"
    ))

    rules.append(Rule(
        name="R10",
        conditions=["rainy", "cold_temperature"],
        conclusion="warning_bring_umbrella_jacket"
    ))

    return rules


# Utility: group facts into output categories

def categorize_facts(facts):
    """
    Organize facts into categories for cleaner output.
    Returns dict with:
      - observations (raw input facts)
      - classifications (derived "...conditions" facts)
      - recommendations ("recommend_..." facts)
      - warnings ("warning_..." facts)
    """
    observations = set()
    classifications = set()
    recommendations = set()
    warnings = set()

    for fact in facts:
        # Raw observable facts that come from the "sensor"/scenario
        if fact in [
            "sunny", "rainy", "stormy", "snowy",
            "warm_temperature", "cold_temperature", "hot_temperature",
            "strong_wind", "daytime"
        ]:
            observations.add(fact)

        # Classification facts (naming convention: contains "conditions")
        elif "conditions" in fact:
            classifications.add(fact)

        # Recommendation facts (naming convention: starts with recommend_)
        elif fact.startswith("recommend_"):
            recommendations.add(fact)

        # Warning facts (naming convention: starts with warning_)
        elif fact.startswith("warning_"):
            warnings.add(fact)

    return {
        "observations": observations,
        "classifications": classifications,
        "recommendations": recommendations,
        "warnings": warnings
    }


# Utility: make internal fact names human-readable

def format_fact(fact):
    """
    Convert internal fact tokens (snake_case) into nice text.
    Also removes leading 'Recommend'/'Warning' and replaces "Conditions".
    """
    formatted = fact.replace("_", " ").title()

    replacements = {
        "Recommend ": "",
        "Warning ": "",
        "Conditions": "Weather"
    }

    for old, new in replacements.items():
        formatted = formatted.replace(old, new)

    return formatted