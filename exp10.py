# Prototype Expert System: Dendral

class Dendral:
    def __init__(self):
        # Knowledge base mapping mass → known molecular structure
        self.knowledge_base = {}

    def add_knowledge(self, mass, structure):
        """Add known molecular mass-to-structure data to the knowledge base."""
        self.knowledge_base[mass] = structure

    def analyze_mass_spectrum(self, mass_spectrum):
        """Analyze given mass spectrum and return possible known structures."""
        possible_structures = []
        for mass in mass_spectrum:
            if mass in self.knowledge_base:
                possible_structures.append(self.knowledge_base[mass])
        return possible_structures

    def generate_candidates(self, molecular_weight):
        """Generate hypothetical candidate molecular structures (prototype placeholder)."""
        candidates = []  # In real DENDRAL, this would generate based on chemistry rules
        return candidates

    def test_candidates(self, candidates):
        """Validate generated candidate structures."""
        valid_structures = []
        for candidate in candidates:
            if self.is_valid_structure(candidate):
                valid_structures.append(candidate)
        return valid_structures

    def is_valid_structure(self, candidate):
        """Check if a structure is valid (placeholder for chemical validation)."""
        return True


# --- Main Program ---
if __name__ == "__main__":
    dendral_system = Dendral()

    # Add known data to the system
    dendral_system.add_knowledge(18, "H2O")     # Water
    dendral_system.add_knowledge(44, "CO2")     # Carbon Dioxide
    dendral_system.add_knowledge(28, "N2")      # Nitrogen gas

    # Simulated input from a mass spectrometer
    mass_spectrum = [18, 28]

    # Analyze the mass spectrum
    results = dendral_system.analyze_mass_spectrum(mass_spectrum)

    # Print results
    if results:
        print("Possible molecular structures identified:")
        for structure in results:
            print(f" - {structure}")
    else:
        print("No known structures found for the given mass spectrum.")
