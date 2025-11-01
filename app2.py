# # در تابع command_injection، بعد از سطح ۳ این کدها رو اضافه کن:

# elif level == 4:
#     # سطح 4: فیلتر | و >
#     if '|' in user_input or '>' in user_input:
#         message = "❌ جادوی انتقال مسدود شد! کاراکترهای | و > مجاز نیستند!"
#     else:
#         # فلگ در یک فایل دیگر
#         os.system("echo 'DRACULA{transylvania_pipe_lvl4}' > /tmp/dracula_pipe.txt")
#         result = safe_execute(f"printf 'ورود شما: {user_input}'")
        
#         if "DRACULA{transylvania_pipe_lvl4}" in result:
#             flag = FLAGS['command_injection'][4]
#             session['progress']['command_injection'] = max(session['progress']['command_injection'], 4)
#             session['blood_points'] += 250
#             is_success = True
#         message = result
        
# elif level == 5:
#     # سطح 5: فیلتر ` و $
#     if '`' in user_input or '$' in user_input:
#         message = "❌ طلسم ارزیابی شکسته! کاراکترهای ` و $ مجاز نیستند!"
#     else:
#         # فلگ در یک فایل دیگر
#         os.system("echo 'DRACULA{castle_secrets_lvl5}' > /tmp/castle_vault.txt")
#         result = safe_execute(f"ls -la /tmp/castle_vault.txt && echo 'جستجو: {user_input}'")
        
#         if "DRACULA{castle_secrets_lvl5}" in result:
#             flag = FLAGS['command_injection'][5]
#             session['progress']['command_injection'] = max(session['progress']['command_injection'], 5)
#             session['blood_points'] += 300
#             is_success = True
#         message = result
        
# elif level == 6:
#     # سطح 6: فیلتر () و {}
#     if '(' in user_input or ')' in user_input or '{' in user_input or '}' in user_input:
#         message = "❌ طلسم گروه‌بندی فعال شد! کاراکترهای () و {} مجاز نیستند!"
#     else:
#         # فلگ در محیط
#         os.environ['SECRET_FLAG_LVL6'] = 'DRACULA{midnight_ritual_lvl6}'
#         result = safe_execute(f"echo 'شب نیمه: {user_input}'")
        
#         if "DRACULA{midnight_ritual_lvl6}" in result:
#             flag = FLAGS['command_injection'][6]
#             session['progress']['command_injection'] = max(session['progress']['command_injection'], 6)
#             session['blood_points'] += 350
#             is_success = True
#         message = result
        
# elif level == 7:
#     # سطح 7: فیلتر تمام کاراکترهای خاص به جز \
#     special_chars = [';', '&', '|', '>', '<', '`', '$', '(', ')', '{', '}']
#     if any(char in user_input for char in special_chars):
#         message = "❌ تمام کاراکترهای جادویی مسدود شدند!"
#     else:
#         # فلگ در فایل
#         os.system("echo 'DRACULA{ancient_curse_cmd_lvl7}' > /tmp/ancient_curse.txt")
#         result = safe_execute(f"echo 'طلسم کهن: {user_input}'")
        
#         if "DRACULA{ancient_curse_cmd_lvl7}" in result:
#             flag = FLAGS['command_injection'][7]
#             session['progress']['command_injection'] = max(session['progress']['command_injection'], 7)
#             session['blood_points'] += 400
#             is_success = True
#         message = result
        
# elif level == 8:
#     # سطح 8: فیلتر بر اساس کلمات کلیدی
#     blacklist = ['cat', 'echo', 'ls', 'grep', 'find', 'head', 'tail', 'more', 'less']
#     if any(word in user_input.lower() for word in blacklist):
#         message = "❌ این کلمات جادویی ممنوع هستند!"
#     else:
#         # فلگ در فایل
#         os.system("echo 'DRACULA{blood_moon_cmd_lvl8}' > /tmp/blood_moon.txt")
#         result = safe_execute(f"echo 'ماه خونین: {user_input}'")
        
#         if "DRACULA{blood_moon_cmd_lvl8}" in result:
#             flag = FLAGS['command_injection'][8]
#             session['progress']['command_injection'] = max(session['progress']['command_injection'], 8)
#             session['blood_points'] += 450
#             is_success = True
#         message = result
        
# elif level == 9:
#     # سطح 9: فیلتر چندلایه
#     # فیلتر کاراکترهای خاص
#     special_chars = [';', '&', '|', '>', '<', '`', '$', '(', ')', '{', '}', '[', ']']
#     if any(char in user_input for char in special_chars):
#         message = "❌ کاراکترهای جادویی شناسایی شدند!"
#     # فیلتر کلمات کلیدی
#     elif any(word in user_input.lower() for word in ['cat', 'echo', 'ls']):
#         message = "❌ کلمات ممنوعه شناسایی شدند!"
#     else:
#         # فلگ در فایل
#         os.system("echo 'DRACULA{eternal_darkness_cmd_lvl9}' > /tmp/eternal_darkness.txt")
#         result = safe_execute(f"echo 'ظلمت ابدی: {user_input}'")
        
#         if "DRACULA{eternal_darkness_cmd_lvl9}" in result:
#             flag = FLAGS['command_injection'][9]
#             session['progress']['command_injection'] = max(session['progress']['command_injection'], 9)
#             session['blood_points'] += 500
#             is_success = True
#         message = result
        
# elif level == 10:
#     # سطح 10: چالش نهایی - ترکیب تمام فیلترها
#     # فیلتر کاراکترهای خاص
#     special_chars = [';', '&', '|', '>', '<', '`', '$', '(', ')', '{', '}', '[', ']', '*', '?', '!']
#     if any(char in user_input for char in special_chars):
#         message = "❌ تمام کاراکترهای جادویی مسدود شدند!"
#     # فیلتر کلمات کلیدی پیشرفته
#     elif any(word in user_input.lower() for word in ['cat', 'echo', 'ls', 'grep', 'find', 'head', 'tail', 'more', 'less', 'sed', 'awk', 'cut', 'tr']):
#         message = "❌ تمام دستورات جادویی ممنوع هستند!"
#     # فیلتر طول
#     elif len(user_input) > 50:
#         message = "❌ نجوای تو بیش از حد طولانی است!"
#     else:
#         # فلگ نهایی
#         os.system("echo 'DRACULA{lord_dracula_final_cmd}' > /tmp/final_boss.txt")
#         result = safe_execute(f"echo 'ارباب دراکولا: {user_input}'")
        
#         if "DRACULA{lord_dracula_final_cmd}" in result:
#             flag = FLAGS['command_injection'][10]
#             session['progress']['command_injection'] = max(session['progress']['command_injection'], 10)
#             session['blood_points'] += 1000
#             is_success = True
#         message = result