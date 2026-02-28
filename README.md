# Weather Advisory System

> Rule-based expert system using forward chaining inference for intelligent weather recommendations

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 🌤️ Overview

An intelligent weather advisory system that processes current weather conditions and provides personalized activity recommendations and safety warnings using production rules and forward chaining inference.

**Key Features:**
- ✅ 10 production rules organized in 3 logical layers
- ✅ Forward chaining inference engine
- ✅ Automatic activity recommendations
- ✅ Safety-prioritized warnings
- ✅ Transparent reasoning with full inference traces

---

## 🎯 What Does It Do?

Input **weather observations** → Get **smart recommendations** and **safety warnings**

**Example:**
```
Input: Stormy, Strong Wind, Rainy, Cold
Output:
  Classification: Dangerous conditions, Poor outdoor conditions
  Recommendation: Indoor activities
  Warnings: ⚠️ STAY INDOORS, Bring umbrella and jacket
  Rules Fired: 5
```

---

## 🚀 Quick Start

### Installation
```bash
# Clone repository
git clone https://github.com/yourusername/Weather-Advisory-Rule-Based-System.git
cd Weather-Advisory-Rule-Based-System

# Run (no dependencies needed!)
python main.py
```

### Output
```
======================================================================
WEATHER ADVISORY SYSTEM
======================================================================

Test 1: Perfect Summer Day
Observed: sunny, warm_temperature, daytime

Inference Trace:
  Iteration 1: Rule R1 fired → Ideal Outdoor Weather
  Iteration 2: Rule R4 fired → Outdoor Sports

Results:
  Weather Classification: ✓ Ideal Outdoor Weather
  Activity Recommendations: → Outdoor Sports
  Rules Fired: 2

[... 3 more scenarios ...]
```

---

## 📂 Project Structure

```
Weather-Advisory-Rule-Based-System/
├── knowledge_base.py      # Rule definitions + inference engine
├── main.py               # Test scenarios + execution
├── REPORT.txt            # Detailed analysis
└── README.md
```

---

## 🧠 Knowledge Base Architecture

### **10 Rules in 3 Layers**

#### **Layer 1: Weather Classification (R1-R3)**
Categorize raw observations into meaningful weather states
```
R1: sunny + warm → ideal_outdoor_conditions
R2: rainy + cold → poor_outdoor_conditions
R3: stormy + strong_wind → dangerous_conditions
```

#### **Layer 2: Activity Recommendations (R4-R7)**
Map weather states to suitable activities
```
R4: ideal_outdoor + daytime → outdoor_sports
R5: sunny + hot → swimming
R6: poor_outdoor → indoor_activities
R7: snowy + cold → winter_sports
```

#### **Layer 3: Safety Precautions (R8-R10)**
Generate health and safety warnings
```
R8: dangerous → stay_indoors
R9: hot + sunny → sunscreen
R10: rainy + cold → umbrella_jacket
```

---

## ⚙️ Forward Chaining Algorithm

### **How It Works:**

1. **Start** with observed weather facts
2. **Find** all rules whose conditions are satisfied
3. **Fire** the first applicable rule, add conclusion to facts
4. **Repeat** until no more rules can fire (fixed point)
5. **Return** all derived conclusions + inference trace

### **Properties:**
- ✅ **Sound:** Only derives valid conclusions
- ✅ **Complete:** Derives all possible conclusions
- ✅ **Terminates:** Guaranteed to stop (acyclic, monotonic rules)

---

## 📊 Test Scenarios

| Scenario | Input | Rules Fired | Key Output |
|----------|-------|-------------|------------|
| Perfect Summer | sunny, warm, daytime | 2 | Outdoor sports |
| Hot Beach | sunny, hot | 2 | Swimming + Sunscreen |
| Cold Rain | rainy, cold | 3 | Indoor + Gear warning |
| Severe Storm | stormy, wind, rainy, cold | 5 | STAY INDOORS |

**Key Insight:** System handles complex scenarios with multiple simultaneous conditions and prioritizes safety.

---

## 🔧 Usage

### Basic Usage
```python
from knowledge_base import get_weather_rules, forward_chain

# Get rule base
rules = get_weather_rules()

# Define observations
weather = ['sunny', 'hot_temperature']

# Run inference
final_facts, trace = forward_chain(rules, weather)

print(f"Rules fired: {len(trace)}")
print(f"Conclusions: {final_facts}")
```

### Add Custom Scenario
Edit `main.py`:
```python
{
    'name': 'Test 5: Foggy Morning',
    'facts': ['foggy', 'cold_temperature'],
    'description': 'Low visibility conditions'
}
```

### Add Custom Rule
Edit `knowledge_base.py`:
```python
rules.append(Rule(
    name="R11",
    conditions=["foggy", "morning"],
    conclusion="recommend_delay_travel"
))
```

---

## 🎓 Educational Value

This project demonstrates:

✅ **Expert Systems** - Rule-based knowledge representation  
✅ **Forward Chaining** - Data-driven inference  
✅ **Production Rules** - IF-THEN logic  
✅ **Knowledge Engineering** - Domain expertise encoding  
✅ **Explainable AI** - Transparent reasoning traces  

Perfect for:
- Understanding symbolic AI approaches
- Learning inference engines
- Rule-based system design
- Explainable AI concepts

---

## 📈 Advantages & Limitations

### **Advantages:**
✅ Transparent reasoning (explainable)  
✅ Easy to maintain and update rules  
✅ No training data required  
✅ Domain expert knowledge directly encoded  

### **Limitations:**
⚠️ Binary logic (no degrees of certainty)  
⚠️ Cannot learn from experience  
⚠️ Limited to explicit rules  

### **Future Enhancements:**
- Fuzzy logic for nuanced conditions
- User preference profiles
- Temporal reasoning (forecasts)
- Integration with weather APIs

---

## 🛠️ Technologies Used

- **Language:** Python 3.6+
- **Paradigm:** Rule-based reasoning, forward chaining
- **Dependencies:** None (pure Python)

---

## 📚 Detailed Report

See [REPORT.txt](REPORT.txt) for complete knowledge base description, inference traces, and correctness validation.

---

## 👤 Author

**Asif Khan**
- Student: B.Sc. Artificial Intelligence, TH Deggendorf
- Project: AI Course - Logic and Rule-Based Systems

---

## 📖 References

- Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.)

---

**Found this helpful? Give it a ⭐!**