
# a = float(input("1 ci reqemi daxil et:"))
# b = float(input("2 ci reqemi daxil et:"))
# op = int(input("emeliyyati secin (+, -, /, *)'"))
#
# if op == "+":
#     result = a + b
#     print(f"Nəticə: {a} + {b} = {result}")
# elif op == "-":
#     result = a - b
#     print(f"Nəticə: {a} - {b} = {result}")
# elif op == "*":
#     result = a * b
#     print(f"Nəticə: {a} * {b} = {result}")
# else:
#     print("Xəta: Yanlış əməliyyat seçdiniz. (+, -, *, /) daxil edin.")




#
# def calculator():
#     try:
#         a = float(input("1-ci rəqəmi daxil edin: "))
#         b = float(input("2-ci rəqəmi daxil edin: "))
#     except ValueError:
#         print("Xəta: Zəhmət olmasa yalnız rəqəm daxil edin.")
#         return
#
#     op = input("Əməliyyatı seçin (+, -, *, /): ").strip()
#
#     if op == "+":
#         result = a + b
#         print(f"Nəticə: {a} + {b} = {result}")
#
#     elif op == "-":
#         result = a - b
#         print(f"Nəticə: {a} - {b} = {result}")
#
#     elif op == "*":
#         result = a * b
#         print(f"Nəticə: {a} * {b} = {result}")
#
#     elif op == "/":
#         try:
#             result = a / b
#             print(f"Nəticə: {a} / {b} = {result}")
#         except ZeroDivisionError:
#             print("Xəta: Sıfıra bölmək olmaz! (2-ci rəqəm 0 ola bilməz.)")
#
#     else:
#         print("Xəta: Yanlış əməliyyat seçdiniz. (+, -, *, /) daxil edin.")
#
#
# if __name__ == "__main__":
#     calculator()

# # Modelin çıxışı (Simulyasiya)
# prediction_class = "Person"
# confidence_score = 0.72  # 72% inam
#
# # Mühəndis tərəfindən təyin olunan Hədd (Hyperparameter)
# CONFIDENCE_THRESHOLD = 0.85
#
# # Yoxlama məntiqi
# is_high_confidence = confidence_score >= CONFIDENCE_THRESHOLD
#
# print(f"Prediction: {prediction_class}")
# print(f"Is Reliable: {is_high_confidence}")
# # Output: False

# if condition_A:
#     # condition_A True olarsa icra olunur
# elif condition_B:
#     # condition_A False, amma condition_B True olarsa icra olunur
# else:
#     # Heç bir şərt ödənmədikdə icra olunur (Fallback)

# raw_value = None  # Bazadan gələn dəyər (bəzən boş ola bilər)
# default_value = 0.0
#
# if raw_value is None:
#     # Dəyər yoxdursa, default dəyəri mənimsət
#     processed_value = default_value
#     log_message = "Warning: Missing data detected. Used default."
# elif isinstance(raw_value, str):
#     # Dəyər string formatındadırsa, float-a çevirməyə çalış
#     processed_value = float(raw_value)
#     log_message = "Info: Data type converted from str to float."
# else:
#     # Dəyər normaldır
#     processed_value = raw_value
#     log_message = "Info: Data is valid."
#
# print(log_message)

# İstifadəçidən gələn sorğu
# prompt = "Mənə bir avtomobil yarat"
#
# # 1. Addım: Intent Classification (Niyyətin təyini - adətən kiçik bir AI modeli edir)
# # Biz sadəlik üçün string analizi edirik
# is_image_request = "şəkil" in prompt or "draw" in prompt or "create image" in prompt
#
# # 2. Addım: Complexity Analysis (Mürəkkəblik təhlili - token sayına görə)
# token_count = len(prompt.split())
# is_complex_task = token_count > 100  # Uzun promtlar mürəkkəb sayılır
#
# selected_model = ""
#
# if is_image_request:
#     selected_model = "DALL-E 3"
# elif is_complex_task:
#     selected_model = "GPT-4-Turbo"
# else:
#     # Qısa və sadə mətn sorğusudur
#     selected_model = "GPT-3.5-Turbo"
#
# print(f"Routing request to: {selected_model}")
# # Sistem bu məntiqlə xərclərə (Cost Optimization) qənaət edir.

