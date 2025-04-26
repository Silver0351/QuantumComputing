"""
Tensor Logic Framework Module

This module provides a rule-based conditional logic system for the phase-polar tensor framework,
allowing for declarative rules that govern transitions and transformations
in the logarithmic holistic gradient system.

Similar to WeakAuras in design, it allows complex conditional logic to be defined
and applied to tensor states with musical notation mapping.
"""

import numpy as np
from utils.tensor_utilities import TensorUtilities

class TensorCondition:
    """Base class for all tensor conditions in the logic framework."""
    
    def __init__(self, description=""):
        """
        Initialize a tensor condition.
        
        Args:
            description: Human-readable description of the condition
        """
        self.description = description
    
    def evaluate(self, tensor_state):
        """
        Evaluate the condition against a tensor state.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            
        Returns:
            result: Boolean indicating if condition is met
            details: Dictionary with details about the evaluation
        """
        raise NotImplementedError("Subclasses must implement evaluate()")
    
    def __and__(self, other):
        """Create an AND condition combining this with another condition."""
        return AndCondition(self, other)
    
    def __or__(self, other):
        """Create an OR condition combining this with another condition."""
        return OrCondition(self, other)
    
    def __invert__(self):
        """Create a NOT condition that inverts this condition."""
        return NotCondition(self)


class AndCondition(TensorCondition):
    """Condition that combines multiple conditions with logical AND."""
    
    def __init__(self, *conditions):
        """
        Initialize an AND condition with multiple sub-conditions.
        
        Args:
            *conditions: Multiple TensorCondition objects to combine with AND
        """
        description = " AND ".join([c.description for c in conditions])
        super().__init__(description)
        self.conditions = conditions
    
    def evaluate(self, tensor_state):
        """
        Evaluate if ALL sub-conditions are met.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            
        Returns:
            result: Boolean indicating if ALL conditions are met
            details: Dictionary with details about each condition's evaluation
        """
        results = []
        details = []
        
        for condition in self.conditions:
            result, detail = condition.evaluate(tensor_state)
            results.append(result)
            details.append(detail)
            
            # Short-circuit if any condition fails
            if not result:
                return False, {
                    "type": "and",
                    "result": False,
                    "failed_at": condition.description,
                    "sub_conditions": details
                }
        
        return True, {
            "type": "and",
            "result": True,
            "sub_conditions": details
        }


class OrCondition(TensorCondition):
    """Condition that combines multiple conditions with logical OR."""
    
    def __init__(self, *conditions):
        """
        Initialize an OR condition with multiple sub-conditions.
        
        Args:
            *conditions: Multiple TensorCondition objects to combine with OR
        """
        description = " OR ".join([c.description for c in conditions])
        super().__init__(description)
        self.conditions = conditions
    
    def evaluate(self, tensor_state):
        """
        Evaluate if ANY sub-condition is met.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            
        Returns:
            result: Boolean indicating if ANY condition is met
            details: Dictionary with details about each condition's evaluation
        """
        results = []
        details = []
        
        for condition in self.conditions:
            result, detail = condition.evaluate(tensor_state)
            results.append(result)
            details.append(detail)
            
            # Short-circuit if any condition succeeds
            if result:
                return True, {
                    "type": "or",
                    "result": True,
                    "succeeded_at": condition.description,
                    "sub_conditions": details
                }
        
        return False, {
            "type": "or",
            "result": False,
            "sub_conditions": details
        }


class NotCondition(TensorCondition):
    """Condition that inverts another condition with logical NOT."""
    
    def __init__(self, condition):
        """
        Initialize a NOT condition that inverts another condition.
        
        Args:
            condition: TensorCondition object to invert
        """
        description = f"NOT ({condition.description})"
        super().__init__(description)
        self.condition = condition
    
    def evaluate(self, tensor_state):
        """
        Evaluate the inverse of the contained condition.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            
        Returns:
            result: Boolean indicating if condition is NOT met
            details: Dictionary with details about the evaluation
        """
        result, detail = self.condition.evaluate(tensor_state)
        
        return not result, {
            "type": "not",
            "result": not result,
            "original_result": result,
            "sub_condition": detail
        }


class PhaseCondition(TensorCondition):
    """Condition that checks phase values in the tensor state."""
    
    def __init__(self, operator, value, dimension=None, position=None, use_tesla=False):
        """
        Initialize a phase condition.
        
        Args:
            operator: String operator ("==", "!=", ">", "<", ">=", "<=")
            value: Phase value in radians to compare against
            dimension: Optional dimension to check (None = average)
            position: Optional (i,j) position tuple to check
            use_tesla: If True, check Tesla node alignment instead of raw value
        """
        op_desc = {
            "==": "equals",
            "!=": "does not equal",
            ">": "is greater than",
            "<": "is less than",
            ">=": "is greater than or equal to",
            "<=": "is less than or equal to"
        }
        
        if use_tesla:
            target = "Tesla alignment"
        else:
            target = "Phase"
            
        if position:
            loc = f"at position {position}"
        elif dimension is not None:
            loc = f"in dimension {dimension}"
        else:
            loc = "average"
            
        description = f"{target} {loc} {op_desc[operator]} {value}"
        
        super().__init__(description)
        self.operator = operator
        self.value = value
        self.dimension = dimension
        self.position = position
        self.use_tesla = use_tesla
    
    def evaluate(self, tensor_state):
        """
        Evaluate if the phase condition is met.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            
        Returns:
            result: Boolean indicating if condition is met
            details: Dictionary with details about the evaluation
        """
        # Get the phase value to check
        if self.position:
            i, j = self.position
            if self.use_tesla:
                actual = TensorUtilities.phase_to_tesla_alignment(tensor_state.phase[i, j])
            else:
                actual = tensor_state.phase[i, j]
                
        elif self.dimension is not None:
            if self.use_tesla:
                alignments = [TensorUtilities.phase_to_tesla_alignment(tensor_state.phase[self.dimension, j]) 
                            for j in range(tensor_state.dimensions)]
                actual = np.mean(alignments)
            else:
                actual = np.mean(tensor_state.phase[self.dimension, :])
                
        else:
            if self.use_tesla:
                alignments = [[TensorUtilities.phase_to_tesla_alignment(tensor_state.phase[i, j]) 
                             for j in range(tensor_state.dimensions)]
                             for i in range(tensor_state.dimensions)]
                actual = np.mean(alignments)
            else:
                actual = np.mean(tensor_state.phase)
        
        # Compare using the specified operator
        if self.operator == "==":
            result = actual == self.value
        elif self.operator == "!=":
            result = actual != self.value
        elif self.operator == ">":
            result = actual > self.value
        elif self.operator == "<":
            result = actual < self.value
        elif self.operator == ">=":
            result = actual >= self.value
        elif self.operator == "<=":
            result = actual <= self.value
        else:
            raise ValueError(f"Unsupported operator: {self.operator}")
        
        return result, {
            "type": "phase",
            "result": result,
            "actual": float(actual),
            "expected": self.value,
            "operator": self.operator,
            "use_tesla": self.use_tesla
        }


class PolarizationCondition(TensorCondition):
    """Condition that checks polarization values in the tensor state."""
    
    def __init__(self, operator, value, dimension=None, position=None, check_strength=False, use_tesla=False):
        """
        Initialize a polarization condition.
        
        Args:
            operator: String operator ("==", "!=", ">", "<", ">=", "<=")
            value: Polarization value in degrees to compare against
            dimension: Optional dimension to check (None = average)
            position: Optional (i,j) position tuple to check
            check_strength: If True, check polarization strength instead of angle
            use_tesla: If True, check Tesla node alignment instead of raw value
        """
        op_desc = {
            "==": "equals",
            "!=": "does not equal",
            ">": "is greater than",
            "<": "is less than",
            ">=": "is greater than or equal to",
            "<=": "is less than or equal to"
        }
        
        if check_strength:
            target = "Polarization strength"
        elif use_tesla:
            target = "Polarization Tesla alignment"
        else:
            target = "Polarization angle"
            
        if position:
            loc = f"at position {position}"
        elif dimension is not None:
            loc = f"in dimension {dimension}"
        else:
            loc = "average"
            
        description = f"{target} {loc} {op_desc[operator]} {value}"
        
        super().__init__(description)
        self.operator = operator
        self.value = value
        self.dimension = dimension
        self.position = position
        self.check_strength = check_strength
        self.use_tesla = use_tesla
    
    def evaluate(self, tensor_state):
        """
        Evaluate if the polarization condition is met.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            
        Returns:
            result: Boolean indicating if condition is met
            details: Dictionary with details about the evaluation
        """
        # Determine which attribute to check
        attribute = "polarization_strength" if self.check_strength else "polarization"
        
        # Get the polarization value to check
        if self.position:
            i, j = self.position
            if self.use_tesla and not self.check_strength:
                actual = TensorUtilities.polarization_to_tesla_alignment(getattr(tensor_state, attribute)[i, j])
            else:
                actual = getattr(tensor_state, attribute)[i, j]
                
        elif self.dimension is not None:
            if self.use_tesla and not self.check_strength:
                alignments = [TensorUtilities.polarization_to_tesla_alignment(getattr(tensor_state, attribute)[self.dimension, j]) 
                            for j in range(tensor_state.dimensions)]
                actual = np.mean(alignments)
            else:
                actual = np.mean(getattr(tensor_state, attribute)[self.dimension, :])
                
        else:
            if self.use_tesla and not self.check_strength:
                alignments = [[TensorUtilities.polarization_to_tesla_alignment(getattr(tensor_state, attribute)[i, j]) 
                             for j in range(tensor_state.dimensions)]
                             for i in range(tensor_state.dimensions)]
                actual = np.mean(alignments)
            else:
                actual = np.mean(getattr(tensor_state, attribute))
        
        # Compare using the specified operator
        if self.operator == "==":
            result = actual == self.value
        elif self.operator == "!=":
            result = actual != self.value
        elif self.operator == ">":
            result = actual > self.value
        elif self.operator == "<":
            result = actual < self.value
        elif self.operator == ">=":
            result = actual >= self.value
        elif self.operator == "<=":
            result = actual <= self.value
        else:
            raise ValueError(f"Unsupported operator: {self.operator}")
        
        return result, {
            "type": "polarization",
            "result": result,
            "actual": float(actual),
            "expected": self.value,
            "operator": self.operator,
            "check_strength": self.check_strength,
            "use_tesla": self.use_tesla
        }


class CoherenceCondition(TensorCondition):
    """Condition that checks coherence values in the tensor state."""
    
    def __init__(self, operator, value, tesla_only=False, dimension=None, position=None):
        """
        Initialize a coherence condition.
        
        Args:
            operator: String operator ("==", "!=", ">", "<", ">=", "<=")
            value: Coherence value to compare against
            tesla_only: If True, check only Tesla nodes
            dimension: Optional dimension to check (None = average)
            position: Optional (i,j) position tuple to check
        """
        op_desc = {
            "==": "equals",
            "!=": "does not equal",
            ">": "is greater than",
            "<": "is less than",
            ">=": "is greater than or equal to",
            "<=": "is less than or equal to"
        }
        
        if tesla_only:
            target = "Tesla node coherence"
        else:
            target = "Coherence"
            
        if position:
            loc = f"at position {position}"
        elif dimension is not None:
            loc = f"in dimension {dimension}"
        else:
            loc = "average"
            
        description = f"{target} {loc} {op_desc[operator]} {value}"
        
        super().__init__(description)
        self.operator = operator
        self.value = value
        self.tesla_only = tesla_only
        self.dimension = dimension
        self.position = position
    
    def evaluate(self, tensor_state):
        """
        Evaluate if the coherence condition is met.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            
        Returns:
            result: Boolean indicating if condition is met
            details: Dictionary with details about the evaluation
        """
        # Get the coherence value to check
        if self.position:
            i, j = self.position
            actual = tensor_state.coherence[i, j]
                
        elif self.dimension is not None:
            if self.tesla_only:
                tesla_mask_row = tensor_state.tesla_mask[self.dimension, :]
                if np.any(tesla_mask_row):
                    actual = np.mean(tensor_state.coherence[self.dimension, :][tesla_mask_row])
                else:
                    actual = 0.0
            else:
                actual = np.mean(tensor_state.coherence[self.dimension, :])
                
        else:
            if self.tesla_only:
                if np.any(tensor_state.tesla_mask):
                    actual = np.mean(tensor_state.coherence[tensor_state.tesla_mask])
                else:
                    actual = 0.0
            else:
                actual = np.mean(tensor_state.coherence)
        
        # Compare using the specified operator
        if self.operator == "==":
            result = actual == self.value
        elif self.operator == "!=":
            result = actual != self.value
        elif self.operator == ">":
            result = actual > self.value
        elif self.operator == "<":
            result = actual < self.value
        elif self.operator == ">=":
            result = actual >= self.value
        elif self.operator == "<=":
            result = actual <= self.value
        else:
            raise ValueError(f"Unsupported operator: {self.operator}")
        
        return result, {
            "type": "coherence",
            "result": result,
            "actual": float(actual),
            "expected": self.value,
            "operator": self.operator,
            "tesla_only": self.tesla_only
        }


class TemporalCondition(TensorCondition):
    """Condition that checks temporal aspects in the tensor state."""
    
    def __init__(self, temporal_type, operator, value, position=None):
        """
        Initialize a temporal condition.
        
        Args:
            temporal_type: Type of temporal aspect to check ("shift", "notation", "signature")
            operator: String operator ("==", "!=", ">", "<", ">=", "<=", "contains")
            value: Value to compare against
            position: Optional (i,j) position tuple to check
        """
        op_desc = {
            "==": "equals",
            "!=": "does not equal",
            ">": "is greater than",
            "<": "is less than",
            ">=": "is greater than or equal to",
            "<=": "is less than or equal to",
            "contains": "contains"
        }
        
        type_desc = {
            "shift": "Temporal shift",
            "notation": "Temporal notation",
            "signature": "Time signature"
        }
        
        if position:
            loc = f"at position {position}"
        else:
            loc = "average"
            
        description = f"{type_desc[temporal_type]} {loc} {op_desc[operator]} {value}"
        
        super().__init__(description)
        self.temporal_type = temporal_type
        self.operator = operator
        self.value = value
        self.position = position
    
    def evaluate(self, tensor_state):
        """
        Evaluate if the temporal condition is met.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            
        Returns:
            result: Boolean indicating if condition is met
            details: Dictionary with details about the evaluation
        """
        # Get the temporal value to check
        if self.temporal_type == "shift":
            if self.position:
                i, j = self.position
                actual = tensor_state.temporal_shift[i, j]
            else:
                actual = np.mean(tensor_state.temporal_shift)
                
        elif self.temporal_type == "notation":
            actual = tensor_state.temporal_notation["accidental"]
            
        elif self.temporal_type == "signature":
            actual = tensor_state.time_signature["description"]
        
        # Compare using the specified operator
        if self.operator == "==":
            result = actual == self.value
        elif self.operator == "!=":
            result = actual != self.value
        elif self.operator == "contains":
            result = self.value in str(actual)
        elif self.operator in [">", "<", ">=", "<="]:
            if self.temporal_type == "notation" or self.temporal_type == "signature":
                raise ValueError(f"Operator {self.operator} not valid for {self.temporal_type}")
            
            if self.operator == ">":
                result = actual > self.value
            elif self.operator == "<":
                result = actual < self.value
            elif self.operator == ">=":
                result = actual >= self.value
            elif self.operator == "<=":
                result = actual <= self.value
        else:
            raise ValueError(f"Unsupported operator: {self.operator}")
        
        return result, {
            "type": f"temporal_{self.temporal_type}",
            "result": result,
            "actual": actual if isinstance(actual, (int, float)) else str(actual),
            "expected": self.value,
            "operator": self.operator
        }


class DigitalRootCondition(TensorCondition):
    """Condition that checks digital root properties in the tensor state."""
    
    def __init__(self, dr_type, operator, value, position=None, dr_value=9):
        """
        Initialize a digital root condition.
        
        Args:
            dr_type: Type of digital root to check ("phase", "polarization", "preservation")
            operator: String operator ("==", "!=", ">", "<", ">=", "<=")
            value: Value to compare against (threshold for preservation %)
            position: Optional (i,j) position tuple to check
            dr_value: Digital root value to check for preservation (3, 6, or 9)
        """
        op_desc = {
            "==": "equals",
            "!=": "does not equal",
            ">": "is greater than",
            "<": "is less than",
            ">=": "is greater than or equal to",
            "<=": "is less than or equal to"
        }
        
        type_desc = {
            "phase": "Phase digital root",
            "polarization": "Polarization digital root",
            "preservation": "Digital root preservation"
        }
        
        if position:
            loc = f"at position {position}"
        else:
            loc = ""
        
        # For preservation type, include the digital root value we're checking
        if dr_type == "preservation":
            description = f"{type_desc[dr_type]} of DR{dr_value} {loc} {op_desc[operator]} {value}%"
        else:    
            description = f"{type_desc[dr_type]} {loc} {op_desc[operator]} {value}"
        
        super().__init__(description)
        self.dr_type = dr_type
        self.operator = operator
        self.value = value
        self.position = position
        self.dr_value = dr_value
    
    def evaluate(self, tensor_state):
        """
        Evaluate if the digital root condition is met.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            
        Returns:
            result: Boolean indicating if condition is met
            details: Dictionary with details about the evaluation
        """
        # Get the digital root value to check
        if self.dr_type == "phase":
            if self.position:
                i, j = self.position
                phase_scaled = tensor_state.phase[i, j] * 9 / (2 * np.pi)
                actual = TensorUtilities.digital_root(phase_scaled)
            else:
                # Average digital root is not meaningful, so we count occurrences
                phase_scaled = tensor_state.phase * 9 / (2 * np.pi)
                drs = [TensorUtilities.digital_root(p) for p in phase_scaled.flatten()]
                actual = drs.count(self.value) / len(drs) * 100  # % of total
                
        elif self.dr_type == "polarization":
            if self.position:
                i, j = self.position
                pol_scaled = tensor_state.polarization[i, j] / 40
                actual = TensorUtilities.digital_root(pol_scaled)
            else:
                # Average digital root is not meaningful, so we count occurrences
                pol_scaled = tensor_state.polarization / 40
                drs = [TensorUtilities.digital_root(p) for p in pol_scaled.flatten()]
                actual = drs.count(self.value) / len(drs) * 100  # % of total
                
        elif self.dr_type == "preservation":
            # Calculate metrics to get preservation values
            metrics = tensor_state.calculate_metrics()
            if self.dr_value == 3:
                actual = metrics["dr3_preservation"]
            elif self.dr_value == 6:
                actual = metrics["dr6_preservation"]
            elif self.dr_value == 9:
                actual = metrics["dr9_preservation"]
            else:
                raise ValueError(f"Digital root preservation only valid for 3, 6, 9, not {self.dr_value}")
        
        # Compare using the specified operator
        if self.operator == "==":
            result = actual == self.value
        elif self.operator == "!=":
            result = actual != self.value
        elif self.operator == ">":
            result = actual > self.value
        elif self.operator == "<":
            result = actual < self.value
        elif self.operator == ">=":
            result = actual >= self.value
        elif self.operator == "<=":
            result = actual <= self.value
        else:
            raise ValueError(f"Unsupported operator: {self.operator}")
        
        return result, {
            "type": f"digital_root_{self.dr_type}",
            "result": result,
            "actual": float(actual) if isinstance(actual, (int, float)) else actual,
            "expected": self.value,
            "operator": self.operator
        }


class TensorAction:
    """Base class for all actions that can be applied to tensor states."""
    
    def __init__(self, description=""):
        """
        Initialize a tensor action.
        
        Args:
            description: Human-readable description of the action
        """
        self.description = description
    
    def apply(self, tensor_state):
        """
        Apply the action to a tensor state.
        
        Args:
            tensor_state: UnifiedTensorState to modify
            
        Returns:
            modified: Boolean indicating if state was modified
            details: Dictionary with details about the action
        """
        raise NotImplementedError("Subclasses must implement apply()")


class PhaseShiftAction(TensorAction):
    """Action that applies a phase shift to the tensor state."""
    
    def __init__(self, shift_angle, pattern="uniform"):
        """
        Initialize a phase shift action.
        
        Args:
            shift_angle: Amount to shift phase in radians
            pattern: Pattern to apply ("uniform", "tesla_nodes", "gradient", "temporal")
        """
        description = f"Apply phase shift of {shift_angle} radians with {pattern} pattern"
        super().__init__(description)
        self.shift_angle = shift_angle
        self.pattern = pattern
    
    def apply(self, tensor_state):
        """
        Apply the phase shift to the tensor state.
        
        Args:
            tensor_state: UnifiedTensorState to modify
            
        Returns:
            modified: Boolean indicating if state was modified
            details: Dictionary with details about the action
        """
        # Store initial state metrics for comparison
        initial_metrics = tensor_state.calculate_metrics()
        
        # Apply the phase shift
        tensor_state.apply_phase_shift(self.shift_angle, self.pattern)
        
        # Calculate new metrics
        final_metrics = tensor_state.calculate_metrics()
        
        return True, {
            "type": "phase_shift",
            "shift_angle": self.shift_angle,
            "pattern": self.pattern,
            "initial_metrics": {k: initial_metrics[k] for k in ["tesla_coherence", "dr3_preservation", "dr6_preservation", "dr9_preservation"]},
            "final_metrics": {k: final_metrics[k] for k in ["tesla_coherence", "dr3_preservation", "dr6_preservation", "dr9_preservation"]}
        }


class PolarizationRotationAction(TensorAction):
    """Action that applies a polarization rotation to the tensor state."""
    
    def __init__(self, rotation_angle, pattern="uniform", strength_adjustment=0.0):
        """
        Initialize a polarization rotation action.
        
        Args:
            rotation_angle: Amount to rotate polarization in degrees
            pattern: Pattern to apply ("uniform", "tesla_nodes", "optimal", "temporal")
            strength_adjustment: Optional adjustment to polarization strength (-1.0 to 1.0)
        """
        description = f"Apply polarization rotation of {rotation_angle}° with {pattern} pattern"
        if strength_adjustment != 0.0:
            description += f" and strength adjustment of {strength_adjustment}"
            
        super().__init__(description)
        self.rotation_angle = rotation_angle
        self.pattern = pattern
        self.strength_adjustment = strength_adjustment
    
    def apply(self, tensor_state):
        """
        Apply the polarization rotation to the tensor state.
        
        Args:
            tensor_state: UnifiedTensorState to modify
            
        Returns:
            modified: Boolean indicating if state was modified
            details: Dictionary with details about the action
        """
        # Store initial state metrics for comparison
        initial_metrics = tensor_state.calculate_metrics()
        
        # Apply the polarization rotation
        tensor_state.apply_polarization_rotation(
            self.rotation_angle, 
            self.pattern,
            self.strength_adjustment
        )
        
        # Calculate new metrics
        final_metrics = tensor_state.calculate_metrics()
        
        return True, {
            "type": "polarization_rotation",
            "rotation_angle": self.rotation_angle,
            "pattern": self.pattern,
            "strength_adjustment": self.strength_adjustment,
            "initial_metrics": {
                "tesla_coherence": initial_metrics["tesla_coherence"],
                "temporal_shift": initial_metrics.get("avg_temporal_shift", 1.0),
                "temporal_notation": initial_metrics.get("temporal_musical_notation", "♮")
            },
            "final_metrics": {
                "tesla_coherence": final_metrics["tesla_coherence"],
                "temporal_shift": final_metrics.get("avg_temporal_shift", 1.0),
                "temporal_notation": final_metrics.get("temporal_musical_notation", "♮")
            }
        }


class TemporalModulationAction(TensorAction):
    """Action that applies temporal modulation to the tensor state."""
    
    def __init__(self, modulation_strength=0.2, pattern="tesla"):
        """
        Initialize a temporal modulation action.
        
        Args:
            modulation_strength: Strength of temporal modulation (0.0 to 1.0)
            pattern: Pattern of modulation ("tesla", "uniform", "gradient")
        """
        description = f"Apply temporal modulation of strength {modulation_strength} with {pattern} pattern"
        super().__init__(description)
        self.modulation_strength = modulation_strength
        self.pattern = pattern
    
    def apply(self, tensor_state):
        """
        Apply the temporal modulation to the tensor state.
        
        Args:
            tensor_state: UnifiedTensorState to modify
            
        Returns:
            modified: Boolean indicating if state was modified
            details: Dictionary with details about the action
        """
        # Store initial state metrics for comparison
        initial_metrics = tensor_state.calculate_metrics()
        
        # Apply the temporal modulation
        tensor_state.apply_temporal_modulation(
            self.modulation_strength, 
            self.pattern
        )
        
        # Calculate new metrics
        final_metrics = tensor_state.calculate_metrics()
        
        return True, {
            "type": "temporal_modulation",
            "modulation_strength": self.modulation_strength,
            "pattern": self.pattern,
            "initial_metrics": {
                "temporal_shift": initial_metrics.get("avg_temporal_shift", 1.0),
                "temporal_notation": initial_metrics.get("temporal_musical_notation", "♮"),
                "time_signature": initial_metrics.get("time_signature", "4/4")
            },
            "final_metrics": {
                "temporal_shift": final_metrics.get("avg_temporal_shift", 1.0),
                "temporal_notation": final_metrics.get("temporal_musical_notation", "♮"),
                "time_signature": final_metrics.get("time_signature", "4/4")
            }
        }


class CompositeAction(TensorAction):
    """Action that combines multiple actions to be applied sequentially."""
    
    def __init__(self, *actions):
        """
        Initialize a composite action with multiple sub-actions.
        
        Args:
            *actions: Multiple TensorAction objects to apply sequentially
        """
        description = " AND THEN ".join([a.description for a in actions])
        super().__init__(description)
        self.actions = actions
    
    def apply(self, tensor_state):
        """
        Apply all actions sequentially to the tensor state.
        
        Args:
            tensor_state: UnifiedTensorState to modify
            
        Returns:
            modified: Boolean indicating if state was modified
            details: Dictionary with details about all actions
        """
        action_results = []
        modified = False
        
        for action in self.actions:
            action_modified, action_details = action.apply(tensor_state)
            modified = modified or action_modified
            action_results.append(action_details)
        
        return modified, {
            "type": "composite",
            "action_count": len(self.actions),
            "modified": modified,
            "action_results": action_results
        }


class TensorTrigger:
    """
    A condition-action pair that triggers an action when a condition is met.
    
    This is the core of the WeakAuras-like system, allowing declarative
    rules to be defined that automatically respond to tensor state changes.
    """
    
    def __init__(self, name, condition, action, description="", cooldown=0):
        """
        Initialize a tensor trigger.
        
        Args:
            name: Unique name for this trigger
            condition: TensorCondition that must be met to trigger the action
            action: TensorAction to apply when triggered
            description: Human-readable description of the trigger
            cooldown: Optional cooldown period (in steps) before trigger can fire again
        """
        self.name = name
        self.condition = condition
        self.action = action
        self.description = description or f"When {condition.description}, then {action.description}"
        self.cooldown = cooldown
        self.cooldown_remaining = 0
        self.last_fired = None
    
    def evaluate(self, tensor_state, force=False):
        """
        Evaluate the trigger against a tensor state and apply action if triggered.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            force: If True, ignore cooldown and force evaluation
            
        Returns:
            triggered: Boolean indicating if trigger fired and action was applied
            details: Dictionary with details about the evaluation and action
        """
        # Check if trigger is on cooldown
        if self.cooldown_remaining > 0 and not force:
            self.cooldown_remaining -= 1
            return False, {
                "name": self.name,
                "triggered": False,
                "reason": "on_cooldown",
                "cooldown_remaining": self.cooldown_remaining
            }
        
        # Evaluate the condition
        condition_met, condition_details = self.condition.evaluate(tensor_state)
        
        if condition_met or force:
            # Apply the action
            modified, action_details = self.action.apply(tensor_state)
            
            # Reset cooldown
            self.cooldown_remaining = self.cooldown
            self.last_fired = tensor_state.calculate_metrics()
            
            return True, {
                "name": self.name,
                "triggered": True,
                "condition_details": condition_details,
                "action_details": action_details,
                "cooldown_set": self.cooldown
            }
        
        return False, {
            "name": self.name,
            "triggered": False,
            "reason": "condition_not_met",
            "condition_details": condition_details
        }


class TensorLogicFramework:
    """
    Main framework class that manages a collection of triggers and applies them to tensor states.
    
    This class implements the full WeakAuras-like system, allowing declarative rule-based
    responses to tensor state changes with detailed logging and parameter delegation.
    """
    
    def __init__(self):
        """Initialize the tensor logic framework."""
        self.triggers = {}
        self.trigger_groups = {}
        self.execution_log = []
        self.current_step = 0
    
    def add_trigger(self, trigger, group=None):
        """
        Add a trigger to the framework.
        
        Args:
            trigger: TensorTrigger to add
            group: Optional group name to organize triggers
            
        Returns:
            success: Boolean indicating if trigger was added successfully
        """
        if trigger.name in self.triggers:
            return False
            
        self.triggers[trigger.name] = trigger
        
        if group:
            if group not in self.trigger_groups:
                self.trigger_groups[group] = []
                
            self.trigger_groups[group].append(trigger.name)
            
        return True
    
    def remove_trigger(self, trigger_name):
        """
        Remove a trigger from the framework.
        
        Args:
            trigger_name: Name of trigger to remove
            
        Returns:
            success: Boolean indicating if trigger was removed successfully
        """
        if trigger_name not in self.triggers:
            return False
            
        # Remove from groups
        for group in self.trigger_groups:
            if trigger_name in self.trigger_groups[group]:
                self.trigger_groups[group].remove(trigger_name)
        
        # Remove trigger
        del self.triggers[trigger_name]
        
        return True
    
    def apply_to_state(self, tensor_state, trigger_names=None, force=False):
        """
        Evaluate triggers against a tensor state and apply actions for triggered conditions.
        
        Args:
            tensor_state: UnifiedTensorState to evaluate against
            trigger_names: Optional list of specific trigger names to evaluate (None = all)
            force: If True, ignore cooldowns and force all triggers to be evaluated
            
        Returns:
            results: Dictionary with results of all trigger evaluations
        """
        results = {
            "step": self.current_step,
            "triggers_evaluated": 0,
            "triggers_fired": 0,
            "details": []
        }
        
        # Determine which triggers to evaluate
        if trigger_names is not None:
            triggers_to_evaluate = {name: self.triggers[name] for name in trigger_names if name in self.triggers}
        else:
            triggers_to_evaluate = self.triggers
        
        # Evaluate each trigger
        for name, trigger in triggers_to_evaluate.items():
            fired, details = trigger.evaluate(tensor_state, force)
            
            results["triggers_evaluated"] += 1
            results["triggers_fired"] += int(fired)
            results["details"].append(details)
        
        # Log the results
        self.execution_log.append(results)
        self.current_step += 1
        
        return results
    
    def create_parameter_delegate(self, parameter_map):
        """
        Create a parameter delegation function for use in triggers.
        
        This allows triggers to use dynamically calculated parameters
        based on the current tensor state.
        
        Args:
            parameter_map: Dictionary mapping parameter names to callables that 
                          calculate parameter values from a tensor state
                          
        Returns:
            delegate: Function that takes a tensor state and returns parameter dictionary
        """
        def parameter_delegate(tensor_state):
            """Calculate parameters from tensor state using parameter map."""
            return {
                name: calculator(tensor_state) 
                for name, calculator in parameter_map.items()
            }
            
        return parameter_delegate
    
    def get_execution_log(self, start_step=None, end_step=None, trigger_name=None):
        """
        Get filtered execution log entries.
        
        Args:
            start_step: Optional start step to filter from (inclusive)
            end_step: Optional end step to filter to (inclusive)
            trigger_name: Optional trigger name to filter by
            
        Returns:
            filtered_log: List of filtered log entries
        """
        # Apply step range filter
        if start_step is not None:
            if end_step is not None:
                filtered_log = [entry for entry in self.execution_log 
                                if start_step <= entry["step"] <= end_step]
            else:
                filtered_log = [entry for entry in self.execution_log 
                                if start_step <= entry["step"]]
        elif end_step is not None:
            filtered_log = [entry for entry in self.execution_log 
                            if entry["step"] <= end_step]
        else:
            filtered_log = self.execution_log.copy()
        
        # Apply trigger name filter
        if trigger_name:
            for i, entry in enumerate(filtered_log):
                filtered_details = []
                for detail in entry["details"]:
                    if detail.get("name") == trigger_name:
                        filtered_details.append(detail)
                
                if filtered_details:
                    filtered_log[i] = {
                        "step": entry["step"],
                        "triggers_evaluated": len(filtered_details),
                        "triggers_fired": sum(1 for d in filtered_details if d.get("triggered", False)),
                        "details": filtered_details
                    }
                else:
                    filtered_log[i] = None
                    
            filtered_log = [entry for entry in filtered_log if entry is not None]
        
        return filtered_log
    
    def get_musical_notation_timeline(self, start_step=None, end_step=None):
        """
        Generate a musical notation timeline from execution log.
        
        This translates tensor state changes into musical notation,
        showing how the phase-polar tensor system evolves over time.
        
        Args:
            start_step: Optional start step to include (inclusive)
            end_step: Optional end step to include (inclusive)
            
        Returns:
            timeline: Dictionary with musical notation timeline
        """
        # Filter log entries
        filtered_log = self.get_execution_log(start_step, end_step)
        
        # Extract musical notation from each step
        timeline = {
            "steps": [],
            "time_signatures": [],
            "accidentals": [],
            "tempo_modifiers": [],
            "notes": [],
            "trigger_events": []
        }
        
        for entry in filtered_log:
            step = entry["step"]
            
            # Add basic step info
            timeline["steps"].append(step)
            
            # Add trigger events at this step
            triggers_fired = [detail["name"] for detail in entry["details"] if detail.get("triggered", False)]
            timeline["trigger_events"].append(triggers_fired)
            
            # Add musical notation if available
            if any("action_details" in detail for detail in entry["details"]):
                # Find action details with most information
                best_details = None
                for detail in entry["details"]:
                    if "action_details" in detail:
                        action_details = detail["action_details"]
                        
                        # For composite actions, use the last action's details
                        if action_details.get("type") == "composite" and action_details.get("action_results"):
                            action_details = action_details["action_results"][-1]
                        
                        if "final_metrics" in action_details:
                            best_details = action_details
                            break
                
                if best_details and "final_metrics" in best_details:
                    metrics = best_details["final_metrics"]
                    
                    # Add available musical notation
                    timeline["time_signatures"].append(metrics.get("time_signature", "4/4"))
                    timeline["accidentals"].append(metrics.get("temporal_notation", "♮"))
                    timeline["tempo_modifiers"].append(metrics.get("temporal_shift", 1.0))
                    
                    # Add placeholder for notes (would be filled with actual notes in a real implementation)
                    timeline["notes"].append({
                        "pattern": "tesla" if "tesla_coherence" in metrics else "standard",
                        "strength": metrics.get("tesla_coherence", 0.5)
                    })
                else:
                    # Add placeholders
                    timeline["time_signatures"].append(None)
                    timeline["accidentals"].append(None)
                    timeline["tempo_modifiers"].append(None)
                    timeline["notes"].append(None)
            else:
                # Add placeholders
                timeline["time_signatures"].append(None)
                timeline["accidentals"].append(None)
                timeline["tempo_modifiers"].append(None)
                timeline["notes"].append(None)
        
        return timeline
    
    def construct_musical_score(self, timeline):
        """
        Construct a musical score from a notation timeline.
        
        This translates the timeline into a formal music-like representation
        that could be rendered as a score or played as audio.
        
        Args:
            timeline: Timeline from get_musical_notation_timeline
            
        Returns:
            score: Dictionary with musical score information
        """
        # Extract key information from timeline
        steps = timeline["steps"]
        signatures = timeline["time_signatures"]
        accidentals = timeline["accidentals"]
        tempos = timeline["tempo_modifiers"]
        notes_info = timeline["notes"]
        
        # Group by time signature to create measures
        measures = []
        current_signature = None
        current_measure = None
        
        for i, step in enumerate(steps):
            signature = signatures[i] or "4/4"  # Default to 4/4
            
            # Start new measure if signature changes
            if signature != current_signature:
                if current_measure:
                    measures.append(current_measure)
                
                current_measure = {
                    "time_signature": signature,
                    "notes": [],
                    "accidentals": [],
                    "tempos": []
                }
                current_signature = signature
            
            # Add to current measure
            if current_measure:
                current_measure["notes"].append(notes_info[i])
                current_measure["accidentals"].append(accidentals[i])
                current_measure["tempos"].append(tempos[i])
        
        # Add final measure
        if current_measure:
            measures.append(current_measure)
        
        # Construct the score
        score = {
            "measures": measures,
            "metadata": {
                "total_steps": len(steps),
                "time_signature_changes": len(set(s for s in signatures if s)),
                "tempo_range": [min(t for t in tempos if t), max(t for t in tempos if t)] if any(tempos) else [1.0, 1.0]
            }
        }
        
        return score


# Factory functions to simplify creating common conditions and actions

def create_tesla_coherence_condition(operator, value):
    """Create a condition checking Tesla node coherence."""
    return CoherenceCondition(operator, value, tesla_only=True)

def create_phase_shift_trigger(name, condition, shift_angle, pattern="uniform", cooldown=0):
    """Create a trigger that applies a phase shift when a condition is met."""
    action = PhaseShiftAction(shift_angle, pattern)
    return TensorTrigger(name, condition, action, cooldown=cooldown)

def create_polarization_rotation_trigger(name, condition, rotation_angle, 
                                        pattern="uniform", strength_adjustment=0.0, cooldown=0):
    """Create a trigger that applies a polarization rotation when a condition is met."""
    action = PolarizationRotationAction(rotation_angle, pattern, strength_adjustment)
    return TensorTrigger(name, condition, action, cooldown=cooldown)

def create_temporal_modulation_trigger(name, condition, modulation_strength=0.2, 
                                      pattern="tesla", cooldown=0):
    """Create a trigger that applies temporal modulation when a condition is met."""
    action = TemporalModulationAction(modulation_strength, pattern)
    return TensorTrigger(name, condition, action, cooldown=cooldown)