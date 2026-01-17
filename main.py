from itertools import product
from myLogic import *

# Model checking
def model_check(knowledge, query):
    symbols = knowledge.symbols().union(query.symbols())

    for values in product([False, True], repeat=len(symbols)):
        model = dict(zip(symbols, values))

        # If KB is true in this model, query must also be true
        if knowledge.evaluate(model):
            if not query.evaluate(model):
                return False

    return True



if __name__ == "__main__":
    # Symbols
    A = Symbol("Alarm")
    E = Symbol("Empty")
    S = Symbol("Armed")

    # Knowledge Base

    knowledge = And(
        Implication(A, E),   # If the alarm is on, the building is empty
        Not(E),              # The building is not empty
        Implication(E, S),   # If the building is empty, the system is armed
        Not(S)               # The system is not armed
    )

    # Queries

    print("Does KB entail Alarm?", model_check(knowledge, A))
    print("Does KB entail Empty?", model_check(knowledge, E))
    print("Does KB entail Armed?", model_check(knowledge, S))
    print("Does KB entail NOT Alarm?", model_check(knowledge, Not(A)))
