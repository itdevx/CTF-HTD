from flask import Flask, render_template, request, session, redirect, url_for
import subprocess
import os
import re

app = Flask(__name__)
app.secret_key = 'dark-secret-vampire-key-2024'
app.config['SESSION_TYPE'] = 'filesystem'

# فلگ‌های هر مرحله
FLAGS = {
    'command_injection': {
        1: 'DRACULA{blood_cmd_inj_lvl1}',
        2: 'DRACULA{eternal_night_cmd_lvl2}',
        3: 'DRACULA{vampire_whisper_cmd_lvl3}',
        4: 'DRACULA{transylvania_pipe_lvl4}',
        5: 'DRACULA{castle_secrets_lvl5}',
        6: 'DRACULA{midnight_ritual_lvl6}',
        7: 'DRACULA{ancient_curse_cmd_lvl7}',
        8: 'DRACULA{blood_moon_cmd_lvl8}',
        9: 'DRACULA{eternal_darkness_cmd_lvl9}',
        10: 'DRACULA{lord_dracula_final_cmd}'
    }
}

def init_user_progress():
    if 'progress' not in session:
        session['progress'] = {
            'command_injection': 0,
            'sql_injection': 0,
            'xss': 0,
            'broken_auth': 0,
            'sensitive_data': 0,
            'xxe': 0,
            'broken_access': 0,
            'security_misconfig': 0,
            'vulnerable_components': 0,
            'insufficient_logging': 0
        }
    if 'player_name' not in session:
        session['player_name'] = 'شکارچی تاریکی'
    if 'blood_points' not in session:
        session['blood_points'] = 0

def safe_execute(command, timeout=3):
    """اجرای ایمن دستورات با مدیریت خطا"""
    try:
        result = subprocess.check_output(
            command,
            shell=True,
            text=True,
            timeout=timeout,
            stderr=subprocess.STDOUT
        )
        return result.strip()
    except subprocess.CalledProcessError as e:
        return f"خطا: {e.output}"
    except subprocess.TimeoutExpired:
        return "زمان اجرای دستور به پایان رسید"
    except Exception as e:
        return f"خطای ناشناخته: {str(e)}"

@app.route('/')
def index():
    init_user_progress()
    return render_template('index.html', 
                         progress=session['progress'],
                         player_name=session['player_name'],
                         blood_points=session['blood_points'])

@app.route('/change_name', methods=['POST'])
def change_name():
    new_name = request.form.get('player_name', 'شکارچی تاریکی')
    session['player_name'] = new_name
    return redirect('/')

@app.route('/command-injection/<int:level>', methods=['GET', 'POST'])
def command_injection(level):
    init_user_progress()
    
    # بررسی دسترسی به سطح
    current_level = session['progress']['command_injection']
    if level > current_level + 1 and level > 1:
        return redirect(f'/command-injection/{current_level + 1}')
    
    message = ""
    flag = ""
    is_success = False
    
    if request.method == 'POST':
        user_input = request.form.get('input', '').strip()
        
        try:
            if level == 1:
                # سطح 1: تزریق ساده - فلگ در خروجی دستور echo پنهان شده
                result = safe_execute(f"echo 'پاسخ طلسم: {user_input}'")
                
                # بررسی اگر کاربر فلگ را پیدا کرده
                if "DRACULA{blood_cmd_inj_lvl1}" in result:
                    flag = FLAGS['command_injection'][1]
                    session['progress']['command_injection'] = max(session['progress']['command_injection'], 1)
                    session['blood_points'] += 100
                    is_success = True
                message = result
                
            elif level == 2:
                # سطح 2: فیلتر فاصله
                if ' ' in user_input:
                    message = "❌ طلسم ضد فاصله فعال شد! فاصله مجاز نیست!"
                else:
                    # ایجاد فایل فلگ
                    os.system("echo 'DRACULA{eternal_night_cmd_lvl2}' > /tmp/vampire_secret.txt")
                    result = safe_execute(f"cat /tmp/vampire_secret.txt && echo 'ورودی: {user_input}'")
                    
                    if "DRACULA{eternal_night_cmd_lvl2}" in result:
                        flag = FLAGS['command_injection'][2]
                        session['progress']['command_injection'] = max(session['progress']['command_injection'], 2)
                        session['blood_points'] += 150
                        is_success = True
                    message = result
                    
            elif level == 3:
                # سطح 3: فیلتر نقطه‌ویرگول و &
                if ';' in user_input or '&' in user_input:
                    message = "❌ نجواهای شیطانی مسدود شد! کاراکترهای ; و & مجاز نیستند!"
                else:
                    # فلگ در محیط سیستمی
                    os.environ['VAMPIRE_FLAG'] = 'DRACULA{vampire_whisper_cmd_lvl3}'
                    result = safe_execute(f"echo 'محیط: {user_input}'")
                    
                    if "DRACULA{vampire_whisper_cmd_lvl3}" in result:
                        flag = FLAGS['command_injection'][3]
                        session['progress']['command_injection'] = max(session['progress']['command_injection'], 3)
                        session['blood_points'] += 200
                        is_success = True
                    message = result
                    
            elif level == 4:
                # سطح 4: فیلتر | و >
                if '|' in user_input or '>' in user_input:
                    message = "❌ جادوی انتقال مسدود شد! کاراکترهای | و > مجاز نیستند!"
                else:
                    result = safe_execute(f"printf 'ورود شما: {user_input}'")
                    
                    if "DRACULA{transylvania_pipe_lvl4}" in result:
                        flag = FLAGS['command_injection'][4]
                        session['progress']['command_injection'] = max(session['progress']['command_injection'], 4)
                        session['blood_points'] += 250
                        is_success = True
                    message = result
                    
            elif level == 5:
                # سطح 5: فیلتر ` و $
                if '`' in user_input or '$' in user_input:
                    message = "❌ طلسم ارزیابی شکسته! کاراکترهای ` و $ مجاز نیستند!"
                else:
                    # فلگ در یک فایل دیگر
                    os.system("echo 'DRACULA{castle_secrets_lvl5}' > /tmp/castle_vault.txt")
                    result = safe_execute(f"ls -la /tmp/castle_vault.txt && echo 'جستجو: {user_input}'")
                    
                    if "DRACULA{castle_secrets_lvl5}" in result:
                        flag = FLAGS['command_injection'][5]
                        session['progress']['command_injection'] = max(session['progress']['command_injection'], 5)
                        session['blood_points'] += 300
                        is_success = True
                    message = result
                    
            elif level == 6:
                # سطح 6: فیلتر () و {}
                if '(' in user_input or ')' in user_input or '{' in user_input or '}' in user_input:
                    message = "❌ طلسم گروه‌بندی فعال شد! کاراکترهای () و {} مجاز نیستند!"
                else:
                    result = safe_execute(f"echo 'شب نیمه: {user_input}'")
                    
                    if "DRACULA{midnight_ritual_lvl6}" in result:
                        flag = FLAGS['command_injection'][6]
                        session['progress']['command_injection'] = max(session['progress']['command_injection'], 6)
                        session['blood_points'] += 350
                        is_success = True
                    message = result
                    
            elif level == 7:
                # سطح 7: فیلتر تمام کاراکترهای خاص به جز \
                special_chars = [';', '&', '|', '>', '<', '`', '$', '(', ')', '{', '}']
                if any(char in user_input for char in special_chars):
                    message = "❌ تمام کاراکترهای جادویی مسدود شدند!"
                else:
                    result = safe_execute(f"echo 'طلسم کهن: {user_input}'")
                    
                    if "DRACULA{ancient_curse_cmd_lvl7}" in result:
                        flag = FLAGS['command_injection'][7]
                        session['progress']['command_injection'] = max(session['progress']['command_injection'], 7)
                        session['blood_points'] += 400
                        is_success = True
                    message = result
                    
            elif level == 8:
                # سطح 8: فیلتر بر اساس کلمات کلیدی
                blacklist = ['cat', 'echo', 'ls', 'grep', 'find', 'head', 'tail', 'more', 'less']
                if any(word in user_input.lower() for word in blacklist):
                    message = "❌ این کلمات جادویی ممنوع هستند!"
                else:
                    result = safe_execute(f"echo 'ماه خونین: {user_input}'")
                    
                    if "DRACULA{blood_moon_cmd_lvl8}" in result:
                        flag = FLAGS['command_injection'][8]
                        session['progress']['command_injection'] = max(session['progress']['command_injection'], 8)
                        session['blood_points'] += 450
                        is_success = True
                    message = result
                    
            elif level == 9:
                # سطح 9: فیلتر چندلایه
                # فیلتر کاراکترهای خاص
                special_chars = [';', '&', '|', '>', '<', '`', '$', '(', ')', '{', '}', '[', ']']
                if any(char in user_input for char in special_chars):
                    message = "❌ کاراکترهای جادویی شناسایی شدند!"
                # فیلتر کلمات کلیدی
                elif any(word in user_input.lower() for word in ['cat', 'echo', 'ls']):
                    message = "❌ کلمات ممنوعه شناسایی شدند!"
                else:
                    result = safe_execute(f"echo 'ظلمت ابدی: {user_input}'")
                    
                    if "DRACULA{eternal_darkness_cmd_lvl9}" in result:
                        flag = FLAGS['command_injection'][9]
                        session['progress']['command_injection'] = max(session['progress']['command_injection'], 9)
                        session['blood_points'] += 500
                        is_success = True
                    message = result
                    
            elif level == 10:
                # سطح 10: چالش نهایی - ترکیب تمام فیلترها
                # فیلتر کاراکترهای خاص
                special_chars = [';', '&', '|', '>', '<', '`', '$', '(', ')', '{', '}', '[', ']', '*', '?', '!']
                if any(char in user_input for char in special_chars):
                    message = "❌ تمام کاراکترهای جادویی مسدود شدند!"
                # فیلتر کلمات کلیدی پیشرفته
                elif any(word in user_input.lower() for word in ['cat', 'echo', 'ls', 'grep', 'find', 'head', 'tail', 'more', 'less', 'sed', 'awk', 'cut', 'tr']):
                    message = "❌ تمام دستورات جادویی ممنوع هستند!"
                # فیلتر طول
                elif len(user_input) > 50:
                    message = "❌ نجوای تو بیش از حد طولانی است!"
                else:
                    result = safe_execute(f"echo 'ارباب دراکولا: {user_input}'")
                    
                    if "DRACULA{lord_dracula_final_cmd}" in result:
                        flag = FLAGS['command_injection'][10]
                        session['progress']['command_injection'] = max(session['progress']['command_injection'], 10)
                        session['blood_points'] += 1000
                        is_success = True
                    message = result
                    
        except Exception as e:
            message = f"🔮 خطای ناشناخته در طلسم: {str(e)}"
    
    session.modified = True
    return render_template(
        f'command_injection/level{level}.html',
        level=level,
        message=message,
        flag=flag,
        is_success=is_success,
        progress=session['progress']['command_injection'],
        blood_points=session['blood_points'],
        player_name=session['player_name']
    )

# ایجاد route برای سایر آسیب‌پذیری‌ها
@app.route('/sql-injection/<int:level>')
def sql_injection(level):
    init_user_progress()
    return "🦇 به زودی فعال می‌شود... در حال ساخت طلسم‌های گورستان"

@app.route('/xss/<int:level>')
def xss(level):
    init_user_progress()
    return "🪞 به زودی فعال می‌شود... در حال ساخت آیینه جادویی"

@app.route('/broken-auth/<int:level>')
def broken_auth(level):
    init_user_progress()
    return "🚪 به زودی فعال می‌شود... در حال ساخت درگاه خون‌آشامان"

if __name__ == '__main__':
    # ایجاد پوشه تمپلیت اگر وجود ندارد
    os.makedirs('templates/command_injection', exist_ok=True)
    app.run(debug=True, host='0.0.0.0', port=5000)