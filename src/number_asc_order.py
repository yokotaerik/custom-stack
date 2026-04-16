from src.custom_stack_class import CustomStack


class NumberAscOrder:

    @staticmethod
    def sort(stack):
        if not isinstance(stack, CustomStack):
            raise TypeError("Parameter must be an instance of CustomStack")
        
        if stack.is_empty():
            return []
        
        elements = []
        temp_stack = CustomStack(stack.size())
        
        try:
            while not stack.is_empty():
                element = stack.pop()
                if not isinstance(element, (int, float)):
                    raise ValueError(f"Non-numeric element found: {element}")
                elements.append(element)
                temp_stack.push(element)
        except Exception as e:
            while not temp_stack.is_empty():
                stack.push(temp_stack.pop())
            raise
        
        sorted_elements = sorted(elements)
        
        for element in reversed(elements):
            stack.push(element)
        
        return sorted_elements
