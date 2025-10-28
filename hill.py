import random

def f(x):
    return -x**2 + 6*x + 5

def hill_climb(iterations=1000, step_size=0.1):
    current_x = random.uniform(-10, 10)
    current_value = f(current_x)
    
    for i in range(iterations):
        neighbor_x = current_x + random.uniform(-step_size, step_size)
        neighbor_value = f(neighbor_x)
        
        if neighbor_value > current_value:
            current_x, current_value = neighbor_x, neighbor_value
            
    return current_x, current_value

if __name__ == "__main__":
    best_x, best_value = hill_climb()
    print("Best solution found:")
    print(f"x = {best_x:.4f}")
    print(f"f(x) = {best_value:.4f}")
