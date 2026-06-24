"""
CareerMentor Telegram Bot - النسخة النهائية
جاهز للتشغيل - فقط ضعي المفاتيح وشغّلي
"""

import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler
import requests

# ⚠️ ضعي المفاتيح هنا
TELEGRAM_TOKEN = TELEGRAM_TOKEN = "YOUR_TELEGRAM_TOKEN"
GROQ_API_KEY = "YOUR_GROQ_API_KEY"

# Groq API
GROQ_BASE_URL = "https://api.groq.com/openai/v1/chat/completions"

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

CHOOSING, CV_INPUT, INTERVIEW_CHOICE, SKILLS_INPUT, CAREER_INPUT = range(5)

def get_groq_response(system_msg, user_message):
    """احصل على رد من Groq API"""
    try:
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 2048,
            "temperature": 0.7
        }
        
        response = requests.post(GROQ_BASE_URL, headers=headers, json=data, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            return result['choices'][0]['message']['content']
        else:
            return f"❌ خطأ API: {response.status_code}"
    
    except Exception as e:
        return f"❌ خطأ: {str(e)}"

def get_main_keyboard():
    keyboard = [
        [KeyboardButton("📝 السيرة الذاتية")],
        [KeyboardButton("🎤 المقابلات")],
        [KeyboardButton("📊 المهارات")],
        [KeyboardButton("🧭 الإرشاد")],
        [KeyboardButton("ℹ️ عن البوت")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)

def get_specializations_keyboard():
    keyboard = [
        [KeyboardButton("برمجة"), KeyboardButton("بيانات")],
        [KeyboardButton("تسويق"), KeyboardButton("تصميم")],
        [KeyboardButton("◀️ رجوع")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = """
🎯 مرحباً بك في CareerMentor Bot! 🚀

أنا مساعدك المهني الذكي، هنا لمساعدتك في الاستعداد لسوق العمل.

اختر من القائمة أسفل الشاشة! 👇
"""
    await update.message.reply_text(welcome_text, reply_markup=get_main_keyboard())
    return CHOOSING

async def about_bot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    about_text = """
ℹ️ **عن CareerMentor Bot**

🎯 **الهدف:**
مساعدة طلاب الجامعة في الاستعداد لسوق العمل

✨ **الميزات:**
✅ تحليل السيرة الذاتية
✅ أسئلة مقابلات واقعية
✅ تحليل المهارات
✅ إرشاد مهني شامل
✅ يستخدم Groq AI (Llama 3.3)
✅ دعم العربية والإنجليزية

اختر خدمة من القائمة! 👇
"""
    await update.message.reply_text(about_text, reply_markup=get_main_keyboard())
    return CHOOSING

async def handle_menu_choice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    
    if "السيرة" in text:
        cv_text = """
📝 **مراجعة السيرة الذاتية**

أرسلي نص سيرتك الذاتية وسأحللها لك وأعطيك:
✅ نقاط القوة
✅ نقاط الضعف
✅ درجة ATS
✅ خطوات التحسين

مثال:
"خريجة علوم حاسوب، متخصصة في Python، بنيت 2 مشروع ويب"

(أرسلي السيرة الآن)
"""
        await update.message.reply_text(cv_text)
        return CV_INPUT
    
    elif "المقابلات" in text:
        interview_text = "🎤 **تحضير المقابلات**\n\nاختري التخصص:"
        await update.message.reply_text(interview_text, reply_markup=get_specializations_keyboard())
        return INTERVIEW_CHOICE
    
    elif "المهارات" in text:
        skills_text = """
📊 **تحليل المهارات**

أرسلي معلومات عن مهاراتك والوظيفة المستهدفة:

مثال:
"مهاراتي: Python, SQL
الهدف: Data Scientist"

(أرسلي الآن)
"""
        await update.message.reply_text(skills_text)
        return SKILLS_INPUT
    
    elif "الإرشاد" in text:
        career_text = """
🧭 **الإرشاد المهني**

أرسلي معلومات عن تخصصك واهتماماتك:

مثال:
"تخصصي: هندسة برمجيات
اهتماماتي: AI والبيانات"

(أرسلي الآن)
"""
        await update.message.reply_text(career_text)
        return CAREER_INPUT
    
    elif "عن" in text:
        return await about_bot(update, context)
    
    else:
        await update.message.reply_text("اختاري من القائمة أسفل الشاشة 👇", reply_markup=get_main_keyboard())
        return CHOOSING

async def handle_cv_input(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cv_text = update.message.text
    await update.message.reply_text("⏳ جاري التحليل...")
    
    system_msg = "أنت خبير في مراجعة السير الذاتية. قدم تحليلاً شاملاً يتضمن: نقاط القوة، نقاط الضعف، درجة ATS من 10، وخطوات التحسين. استخدم الرموز ✅ و ❌ للوضوح."
    prompt = f"قيّم هذه السيرة الذاتية:\n\n{cv_text}"
    
    result = get_groq_response(system_msg, prompt)
    
    if len(result) > 4096:
        parts = [result[i:i+4096] for i in range(0, len(result), 4096)]
        for part in parts:
            await update.message.reply_text(part)
    else:
        await update.message.reply_text(result)
    
    await update.message.reply_text("اختر خدمة أخرى:", reply_markup=get_main_keyboard())
    return CHOOSING

async def handle_interview_choice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    specialization = update.message.text.strip()
    
    if "رجوع" in specialization:
        await update.message.reply_text("اختر خدمة:", reply_markup=get_main_keyboard())
        return CHOOSING
    
    await update.message.reply_text(f"⏳ جاري توليد أسئلة {specialization}...")
    
    system_msg = f"أنت مدرب مقابلات وظيفية متخصص في {specialization}. ولّد أسئلة مع إجابات نموذجية بأسلوب STAR ونصائح عملية."
    prompt = f"أعطني 5 أسئلة مقابلة واقعية في مجال {specialization} مع إجابات نموذجية ونصائح."
    
    result = get_groq_response(system_msg, prompt)
    
    if len(result) > 4096:
        parts = [result[i:i+4096] for i in range(0, len(result), 4096)]
        for i, part in enumerate(parts, 1):
            await update.message.reply_text(f"الجزء {i}:\n{part}")
    else:
        await update.message.reply_text(result)
    
    await update.message.reply_text("اختر خدمة أخرى:", reply_markup=get_main_keyboard())
    return CHOOSING

async def handle_skills_input(update: Update, context: ContextTypes.DEFAULT_TYPE):
    skills_text = update.message.text
    await update.message.reply_text("⏳ جاري التحليل...")
    
    system_msg = "أنت محلل مسارات وظيفية. حلل الفجوة بين المهارات الحالية والوظيفة المستهدفة. قدم: المهارات الناقصة بالأولوية، مصادر تعلم مجانية، وخطة عمل 3 شهور."
    prompt = f"حلل المهارات والفجوة:\n\n{skills_text}"
    
    result = get_groq_response(system_msg, prompt)
    
    if len(result) > 4096:
        parts = [result[i:i+4096] for i in range(0, len(result), 4096)]
        for part in parts:
            await update.message.reply_text(part)
    else:
        await update.message.reply_text(result)
    
    await update.message.reply_text("اختر خدمة أخرى:", reply_markup=get_main_keyboard())
    return CHOOSING

async def handle_career_input(update: Update, context: ContextTypes.DEFAULT_TYPE):
    career_text = update.message.text
    await update.message.reply_text("⏳ جاري تحليل المسارات...")
    
    system_msg = "أنت مستشار مسارات وظيفية. قدم إرشادات شاملة تتضمن: المسارات الوظيفية المناسبة، فرص النمو، المهارات الأساسية، والخطوات العملية."
    prompt = f"قدم إرشادات مهنية شاملة:\n\n{career_text}"
    
    result = get_groq_response(system_msg, prompt)
    
    if len(result) > 4096:
        parts = [result[i:i+4096] for i in range(0, len(result), 4096)]
        for i, part in enumerate(parts, 1):
            await update.message.reply_text(f"الجزء {i}:\n{part}")
    else:
        await update.message.reply_text(result)
    
    await update.message.reply_text("اختر خدمة أخرى:", reply_markup=get_main_keyboard())
    return CHOOSING

def main():
    print("🚀 بدء CareerMentor Telegram Bot...")
    
    application = Application.builder().token(TELEGRAM_TOKEN).build()
    
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            CHOOSING: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_menu_choice)],
            CV_INPUT: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_cv_input)],
            INTERVIEW_CHOICE: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_interview_choice)],
            SKILLS_INPUT: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_skills_input)],
            CAREER_INPUT: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_career_input)],
        },
        fallbacks=[CommandHandler('start', start)],
    )
    
    application.add_handler(conv_handler)
    
    print("✅ البوت يعمل الآن!")
    application.run_polling()

if __name__ == '__main__':
    main()
