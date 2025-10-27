# Experiment No:- 09
# Bayesian Network Example (Burglary-Earthquake-Alarm)

from pgmpy.models import BayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# Define the structure of the Bayesian Network
model = BayesianNetwork([
    ('B', 'A'),  # Burglary causes Alarm
    ('E', 'A'),  # Earthquake causes Alarm
    ('A', 'D'),  # Alarm causes David to call
    ('A', 'S')   # Alarm causes Sophia to call
])

# Define the CPDs (Conditional Probability Distributions)
cpd_b = TabularCPD(variable='B', variable_card=2, values=[[0.999], [0.001]])
cpd_e = TabularCPD(variable='E', variable_card=2, values=[[0.998], [0.002]])

cpd_a = TabularCPD(
    variable='A',
    variable_card=2,
    values=[
        [0.999, 0.71, 0.06, 0.05],  # P(A=0 | B,E)
        [0.001, 0.29, 0.94, 0.95]   # P(A=1 | B,E)
    ],
    evidence=['B', 'E'],
    evidence_card=[2, 2]
)

cpd_d = TabularCPD(
    variable='D',
    variable_card=2,
    values=[
        [0.99, 0.3],  # P(D=0 | A)
        [0.01, 0.7]   # P(D=1 | A)
    ],
    evidence=['A'],
    evidence_card=[2]
)

cpd_s = TabularCPD(
    variable='S',
    variable_card=2,
    values=[
        [0.95, 0.4],  # P(S=0 | A)
        [0.05, 0.6]   # P(S=1 | A)
    ],
    evidence=['A'],
    evidence_card=[2]
)

# Add the CPDs to the model
model.add_cpds(cpd_b, cpd_e, cpd_a, cpd_d, cpd_s)

# Check if the model is valid
assert model.check_model(), "Model is invalid!"

# Perform inference using Variable Elimination
inference = VariableElimination(model)

# Query: What is P(Alarm | B=0, E=0, D=1, S=1)?
result = inference.query(variables=['A'], evidence={'B': 0, 'E': 0, 'D': 1, 'S': 1})

# Print result
print(result)
