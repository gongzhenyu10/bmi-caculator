# BMI Record Model: stores personal info and calculates BMI / health status based on WHO standards
class BMIRecord:
    def __init__(self, name: str, height: float, weight: float):
        self.__name = ""
        self.__height = 0.0
        self.__weight = 0.0
        self.set_name(name)
        self.set_height(height)
        self.set_weight(weight)

    def get_name(self) -> str:
        return self.__name

    # Validate name: cannot be empty after removing extra spaces
    def set_name(self, name: str):
        name = name.strip()
        if not name:
            raise ValueError("Name cannot be empty")
        self.__name = name

    def get_height(self) -> float:
        return self.__height

    # Validate height: must be a positive number
    def set_height(self, height: float):
        if height <= 0:
            raise ValueError(f"Height must be greater than 0, got {height}")
        self.__height = height

    def get_weight(self) -> float:
        return self.__weight

    # Validate weight: must be a positive number
    def set_weight(self, weight: float):
        if weight <= 0:
            raise ValueError(f"Weight must be greater than 0, got {weight}")
        self.__weight = weight

    # Core BMI calculation formula
    def calculate_bmi(self) -> float:
        return self.__weight / (self.__height ** 2)

    # BMI classification: WHO adult standard (8 levels)
    def get_health_status(self) -> str:
        bmi = self.calculate_bmi()
        if bmi < 16.0:
            return "Severely underweight"
        elif 16.0 <= bmi < 17.0:
            return "Moderately underweight"
        elif 17.0 <= bmi < 18.5:
            return "Mildly underweight"
        elif 18.5 <= bmi < 25.0:
            return "Normal weight"
        elif 25.0 <= bmi < 30.0:
            return "Overweight (Pre-obese)"
        elif 30.0 <= bmi < 35.0:
            return "Obese Class I (Moderate)"
        elif 35.0 <= bmi < 40.0:
            return "Obese Class II (Severe)"
        else:
            return "Obese Class III (Morbid)"

    # Comorbidity risk level matching each BMI grade
    def get_risk_level(self) -> str:
        bmi = self.calculate_bmi()
        if bmi < 16.0:
            return "High (Malnutrition risk)"
        elif 16.0 <= bmi < 17.0:
            return "Medium"
        elif 17.0 <= bmi < 18.5:
            return "Low"
        elif 18.5 <= bmi < 25.0:
            return "Low (Reference)"
        elif 25.0 <= bmi < 30.0:
            return "Increased"
        elif 30.0 <= bmi < 35.0:
            return "High"
        elif 35.0 <= bmi < 40.0:
            return "Very high"
        else:
            return "Extremely high"

    # Format record info for clean console output
    def __str__(self) -> str:
        return (f"Name: {self.__name} | "
                f"Height: {self.__height}m | Weight: {self.__weight}kg | "
                f"BMI: {self.calculate_bmi():.2f} | "
                f"Status: {self.get_health_status()} | "
                f"Risk: {self.get_risk_level()}")
