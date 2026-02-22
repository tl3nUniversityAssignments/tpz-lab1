import math
import sys

# Константи згідно з вимогами
N = 21
MIN_VAL = -100 - N  # -121
MAX_VAL = 100 + N   # 121
EPSILON = 1e-8

def is_zero(value):
    """Перевіряє, чи є число фактично нулем з урахуванням похибки."""
    return abs(value) <= EPSILON

def get_valid_input(prompt, forbid_zero=False):
    """Зчитує числове значення від користувача з перевіркою коректності."""
    while True:
        try:
            val_str = input(prompt).strip()
            val = float(val_str)
            
            # Перевірка меж діапазону
            if not (MIN_VAL <= val <= MAX_VAL):
                raise ValueError(f"Число має бути в проміжку [{MIN_VAL}; {MAX_VAL}].")
            
            # Перевірка на нуль, якщо це вимагається (наприклад, для відрізків a та b)
            if forbid_zero and is_zero(val):
                raise ValueError("Значення не може дорівнювати 0 для цього параметра.")
                
            return val
        except ValueError as e:
            # Виведення повідомлення про помилку та дії для виправлення
            print(f"\nПомилка: {e}")
            print("Дія з виправлення: Будь ласка, введіть коректне числове значення, що відповідає умовам.\n")

def get_intersection(line1, line2):
    """
    Знаходить точку перетину двох прямих за допомогою формул Крамера.
    Повертає:
    - Точку (x, y) у вигляді кортежу
    - 'PARALLEL', якщо паралельні
    - 'COINCIDE', якщо співпадають
    """
    A1, B1, C1 = line1
    A2, B2, C2 = line2
    
    det = A1 * B2 - A2 * B1
    
    if is_zero(det):
        # Якщо визначник нуль, перевіряємо чи вони співпадають
        det_x = C1 * B2 - C2 * B1
        det_y = A1 * C2 - A2 * C1
        if is_zero(det_x) and is_zero(det_y):
            return 'COINCIDE'
        else:
            return 'PARALLEL'
    else:
        # Формули Крамера
        x = -(C1 * B2 - C2 * B1) / det
        y = -(A1 * C2 - A2 * C1) / det
        
        # Уникнення проблеми -0.0
        x = 0.0 if is_zero(x) else x
        y = 0.0 if is_zero(y) else y
        
        return (x, y)

def are_points_equal(p1, p2):
    """Перевіряє, чи дві точки співпадають з урахуванням похибки."""
    if p1 in ('PARALLEL', 'COINCIDE') or p2 in ('PARALLEL', 'COINCIDE'):
        return False
    return is_zero(p1[0] - p2[0]) and is_zero(p1[1] - p2[1])

def main():
    print(f"=== Програма аналізу взаємного розміщення прямих (Варіант {N}) ===")
    print(f"Усі координати та параметри мають бути в межах від {MIN_VAL} до {MAX_VAL}.\n")
    
    lines = []
    
    # --- Введення першої прямої (через 2 точки) ---
    print("Задайте параметри першої прямої (через дві точки):")
    while True:
        x1 = get_valid_input("Введіть x1: ")
        y1 = get_valid_input("Введіть y1: ")
        x2 = get_valid_input("Введіть x2: ")
        y2 = get_valid_input("Введіть y2: ")
        
        # Перевірка: точки не повинні співпадати
        dist_sq = (x1 - x2)**2 + (y1 - y2)**2
        if is_zero(dist_sq):
            print("\nПомилка: Точки (x1, y1) та (x2, y2) співпадають.")
            print("Дія з виправлення: Введіть координати двох РІЗНИХ точок.\n")
        else:
            # Зведення до загального вигляду Ax + By + C = 0
            A1 = y2 - y1
            B1 = x1 - x2
            C1 = y1 * x2 - y2 * x1
            lines.append((A1, B1, C1))
            break
            
    # --- Введення другої та третьої прямих (рівняння у відрізках) ---
    ab_pairs = []
    for i in range(2, 4):
        print(f"\nЗадайте параметри прямої №{i} (відрізки на осях a, b != 0):")
        while True:
            a = get_valid_input(f"Введіть a{i}: ", forbid_zero=True)
            b = get_valid_input(f"Введіть b{i}: ", forbid_zero=True)
            
            # Якщо це третя пряма, її відрізки не повинні співпадати з другою
            if i == 3:
                prev_a, prev_b = ab_pairs[0]
                if is_zero(a - prev_a) and is_zero(b - prev_b):
                    print("\nПомилка: Пари відрізків (a, b) для 2-ї та 3-ї прямої співпадають.")
                    print("Дія з виправлення: Згідно з умовою, введіть неспівпадаючі значення.\n")
                    continue
            
            ab_pairs.append((a, b))
            # Рівняння: bx + ay - ab = 0
            A_i = b
            B_i = a
            C_i = -a * b
            lines.append((A_i, B_i, C_i))
            break

    # --- Аналіз перетинів ---
    L1, L2, L3 = lines[0], lines[1], lines[2]
    
    rel_12 = get_intersection(L1, L2)
    rel_23 = get_intersection(L2, L3)
    rel_13 = get_intersection(L1, L3)
    
    relations = [rel_12, rel_23, rel_13]
    points = [r for r in relations if isinstance(r, tuple)]
    
    unique_points = []
    for p in points:
        is_unique = True
        for up in unique_points:
            if are_points_equal(p, up):
                is_unique = False
                break
        if is_unique:
            unique_points.append(p)
            
    coincide_count = relations.count('COINCIDE')
    
    print("\n=== Результат ===")
    
    # Логіка визначення взаємного положення
    if coincide_count == 3:
        print("Прямі співпадають")
    elif coincide_count == 1:
        # Дві прямі співпадають, отже фактично маємо 2 прямі
        if len(unique_points) == 1:
            p = unique_points[0]
            print(f"Єдина точка перетину прямих (x0, y0), x0=<{p[0]:.4f}>, y0=<{p[1]:.4f}>")
        else:
            print("Прямі не перетинаються")
    else:
        # Прямі не співпадають (кожна пряма унікальна)
        num_pts = len(unique_points)
        if num_pts == 0:
            print("Прямі не перетинаються")
        elif num_pts == 1:
            p = unique_points[0]
            print(f"Єдина точка перетину прямих (x0, y0), x0=<{p[0]:.4f}>, y0=<{p[1]:.4f}>")
        elif num_pts == 2:
            p1, p2 = unique_points[0], unique_points[1]
            print(f"Дві точки перетину прямих (x1, y1)=<{p1[0]:.4f}, {p1[1]:.4f}>, (x2, y2)=<{p2[0]:.4f}, {p2[1]:.4f}>")
        elif num_pts == 3:
            p1, p2, p3 = unique_points[0], unique_points[1], unique_points[2]
            print(f"Три точки перетину прямих (x1, y1), (x2, y2), (x3, y3), "
                  f"x1=<{p1[0]:.4f}>, y1=<{p1[1]:.4f}>, "
                  f"x2=<{p2[0]:.4f}>, y2=<{p2[1]:.4f}>, "
                  f"x3=<{p3[0]:.4f}>, y3=<{p3[1]:.4f}>, i=1,2,3")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nПрограму завершено користувачем.")
        sys.exit(0)
    except Exception as e:
        print(f"\nВиникла непередбачена помилка: {e}")