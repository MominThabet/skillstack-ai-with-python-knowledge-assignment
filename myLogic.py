
# -----------------------------
# Logical sentence definitions
# -----------------------------

class Sentence:
    def evaluate(self, model):
        raise NotImplementedError

    def symbols(self):
        raise NotImplementedError


class Symbol(Sentence):
    def __init__(self, name):
        self.name = name

    def evaluate(self, model):
        return model[self.name]

    def symbols(self):
        return {self.name}

    def __repr__(self):
        return self.name


class Not(Sentence):
    def __init__(self, operand):
        self.operand = operand

    def evaluate(self, model):
        return not self.operand.evaluate(model)

    def symbols(self):
        return self.operand.symbols()

    def __repr__(self):
        return f"¬{self.operand}"


class And(Sentence):
    def __init__(self, *conjuncts):
        self.conjuncts = conjuncts

    def evaluate(self, model):
        return all(c.evaluate(model) for c in self.conjuncts)

    def symbols(self):
        return set().union(*[c.symbols() for c in self.conjuncts])

    def __repr__(self):
        return f"({' ∧ '.join(map(str, self.conjuncts))})"


class Implication(Sentence):
    def __init__(self, antecedent, consequent):
        self.antecedent = antecedent
        self.consequent = consequent

    def evaluate(self, model):
        return (not self.antecedent.evaluate(model)) or self.consequent.evaluate(model)

    def symbols(self):
        return self.antecedent.symbols().union(self.consequent.symbols())

    def __repr__(self):
        return f"({self.antecedent} → {self.consequent})"
