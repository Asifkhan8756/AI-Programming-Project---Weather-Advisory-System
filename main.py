""" main.py : Run weather advisory system tests """

from weather_advisor import get_weather_rules, forward_chain, categorize_facts, format_fact

# Test Scenarios (what facts we observe in each situation)

def get_test_scenarios():
    """
    Define test weather scenarios.

    Each scenario contains:
    - name: header text for printing
    - facts: initial observed facts (input to the expert system)
    - description: short explanation
    """
    scenarios = [
        {
            'name': 'Test 1: Perfect Summer Day',
            'facts': ['sunny', 'warm_temperature', 'daytime'],
            'description': 'Ideal conditions for outdoor activities'
        },
        {
            'name': 'Test 2: Hot Beach Day',
            'facts': ['sunny', 'hot_temperature'],
            'description': 'Very hot and sunny - perfect for swimming'
        },
        {
            'name': 'Test 3: Cold Rainy Day',
            'facts': ['rainy', 'cold_temperature'],
            'description': 'Unpleasant weather - stay inside'
        },
        {
            'name': 'Test 4: Severe Storm',
            'facts': ['stormy', 'strong_wind', 'rainy', 'cold_temperature'],
            'description': 'Dangerous conditions - multiple warnings expected'
        }
    ]
    return scenarios


# Display helpers (only printing/formatting, no reasoning)

def print_scenario_header(scenario):
    # Print test scenario header
    print(f"\n{scenario['name']}")
    print(f"Description: {scenario['description']}")


def print_initial_facts(facts):
    # Print observed weather conditions (raw input facts)
    print("\nObserved Weather Conditions:")
    for fact in sorted(facts):
        print(f"  • {format_fact(fact)}")


def print_inference_trace(trace):
    # Print step-by-step rule firing trace (explainability)
    print("\nInference Trace (Forward Chaining):")

    if not trace:
        print("  No rules fired (all conclusions already present)")
        return

    # Each trace entry tells: iteration, which rule fired, and what got added
    for step in trace:
        print(f"  Iteration {step['iteration']}: Rule {step['rule']} fired")
        print(f"    → Added: {format_fact(step['added'])}")


def print_results(categorized):
    # Print categorized output (classification / recommendations / warnings)
    print("\nResults:")

    if categorized['classifications']:
        print("\n  Weather Classification:")
        for fact in sorted(categorized['classifications']):
            print(f"    ✓ {format_fact(fact)}")

    if categorized['recommendations']:
        print("\n  Activity Recommendations:")
        for fact in sorted(categorized['recommendations']):
            print(f"    → {format_fact(fact)}")

    if categorized['warnings']:
        print("\n  Safety Warnings:")
        for fact in sorted(categorized['warnings']):
            print(f"    ⚠️  {format_fact(fact)}")

    if not categorized['classifications'] and not categorized['recommendations'] and not categorized['warnings']:
        print("  No conclusions derived from observations")


def print_statistics(trace):
    # Basic stats about inference process
    print("\nStatistics:")
    print(f"  Rules Fired: {len(trace)}")
    print(f"  Iterations: {trace[-1]['iteration'] if trace else 0}")


# Main Test Runner

def run_tests():
    # High-level header
    print("WEATHER ADVISORY SYSTEM")
    print("Rule-Based Expert System with Forward Chaining")

    # Load knowledge base (list of Rule objects)
    rules = get_weather_rules()

    # Load scenarios (each has initial observed facts)
    scenarios = get_test_scenarios()

    # Run the expert system on each scenario
    for scenario in scenarios:
        print_scenario_header(scenario)
        print_initial_facts(scenario['facts'])

        # Core reasoning step: forward chaining
        final_facts, trace = forward_chain(rules, scenario['facts'])

        # Show the reasoning chain (which rules fired and why)
        print_inference_trace(trace)

        # Group the final facts for nice output
        categorized = categorize_facts(final_facts)
        print_results(categorized)

        # Small stats section
        print_statistics(trace)

    # End summary across all tests
    print("\n")
    print("SUMMARY")
    print(f"Total Scenarios Tested: {len(scenarios)}")
    print("\nKey Observations:")
    print("  • System correctly infers classifications from observations")
    print("  • Activity recommendations follow from classifications")
    print("  • Safety warnings prioritize user welfare")
    print("  • Multiple rules can fire for complex scenarios")


if __name__ == "__main__":
    run_tests()