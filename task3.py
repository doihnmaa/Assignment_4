def analyze_methods(data):
    report = {}
    for methods in data:
        method = methods["method"]
        error = methods["error"]
        time = methods["time_ms"]
        if method not in report:
            report[method] = {"max_error": error, "total_time_ms": time, "iterations_count":1}
        else:
            report[method]["max_error"] = max(error, report[method]["max_error"])
            report[method]["total_time_ms"] += time
            report[method]["iterations_count"] += 1
    return report
experiments_data = [
{"method": "Euler", "iteration": 1, "error": 0.15, "time_ms": 1.2},
{"method": "Runge-Kutta", "iteration": 1, "error": 0.01,"time_ms": 3.5},
{"method": "Euler", "iteration": 2, "error": 0.18,"time_ms": 1.3},
{"method": "Runge-Kutta", "iteration": 2, "error": 0.008,"time_ms": 3.6},
{"method": "Euler", "iteration": 3, "error": 0.22,"time_ms": 1.2},
{"method": "Newton", "iteration": 1, "error": 0.05,"time_ms": 2.1}]
result = analyze_methods(experiments_data)
print("Звіт по методах:")
for method,stats in result.items():
    print(f"метод: {method}, "
          f"максимальна похибка: {stats["max_error"]},"
          f" загальний час: {stats["total_time_ms"]},"
          f" кількість ітерацій: {stats["iterations_count"]}")