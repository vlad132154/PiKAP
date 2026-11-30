import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from pyowm import OWM

# --- Конфигурация ---
BOT_TOKEN = '-'
OWM_KEY = '-'

logging.basicConfig(level=logging.INFO)

# --- Инициализация ---
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# --- Определение состояний (FSM) ---
class WeatherStates(StatesGroup):
    waiting_for_city = State()   # Состояние 1: ждём город
    showing_weather = State()    # Состояние 2: показали погоду
    finished = State()           # Состояние 3: завершено

# --- Клавиатуры ---
def get_main_reply_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.button(text="🌤 Узнать погоду")
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)

def get_weather_inline_keyboard():
    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Другой город", callback_data="change_city")
    builder.button(text="❌ Завершить", callback_data="finish")
    return builder.as_markup()

# --- Получение погоды ---
def fetch_weather(city: str) -> str:
    try:
        owm = OWM(OWM_KEY)
        mgr = owm.weather_manager()
        observation = mgr.weather_at_place(city)
        w = observation.weather
        temperature = w.temperature('celsius')

        t = str(round(temperature['temp'])) + " °C"
        t0 = str(round(temperature['feels_like'])) + " °C"
        pressure = round(w.pressure['press'] / 1.333)
        wind = w.wind()

        if 337.5 < wind['deg'] <= 360 or wind['deg'] <= 22.5:
            direction = "северный"
        elif 22.5 < wind['deg'] <= 67.5:
            direction = "северо-восточный"
        elif 67.5 < wind['deg'] <= 112.5:
            direction = "восточный"
        elif 112.5 < wind['deg'] <= 157.5:
            direction = "юго-восточный"
        elif 157.5 < wind['deg'] <= 202.5:
            direction = "южный"
        elif 202.5 < wind['deg'] <= 247.5:
            direction = "юго-западный"
        elif 247.5 < wind['deg'] <= 292.5:
            direction = "западный"
        else:
            direction = "северо-западный"

        return (f"Погода в городе: {city.title()}\n"
                f"🌡 Температура: {t}\n"
                f"🤔 Ощущается как: {t0}\n"
                f"💧 Влажность: {w.humidity}%\n"
                f"📊 Давление: {pressure} мм рт.ст.\n"
                f"💨 Скорость ветра: {wind['speed']} м/с\n"
                f"🧭 Направление ветра: {direction}")
    except Exception:
        return "Проверьте название города!"

# --- Обработчики ---
@dp.message(CommandStart())
async def cmd_start(message: types.Message, state: FSMContext):
    await state.set_state(WeatherStates.waiting_for_city)
    await message.answer(
        "Привет! Я бот погоды.\n"
        "Нажми на кнопку ниже или просто напиши название города.",
        reply_markup=get_main_reply_keyboard()
    )

@dp.message(WeatherStates.waiting_for_city, F.text)
async def process_city(message: types.Message, state: FSMContext):
    if message.text == "🌤 Узнать погоду":
        await message.answer("Напиши название города:")
        return

    city = message.text.strip()
    weather_text = fetch_weather(city)

    if "Проверьте название" in weather_text:
        await message.answer(weather_text)
    else:
        await state.set_state(WeatherStates.showing_weather)
        await state.update_data(last_city=city)
        await message.answer(weather_text,
                             reply_markup=get_weather_inline_keyboard())

@dp.callback_query(F.data == "change_city")
async def callback_change_city(call: types.CallbackQuery, state: FSMContext):
    await state.set_state(WeatherStates.waiting_for_city)
    await call.message.edit_reply_markup(reply_markup=None)
    await call.message.answer(
        "Хорошо! Напиши название другого города или нажми на кнопку.",
        reply_markup=get_main_reply_keyboard()
    )
    await call.answer()

@dp.callback_query(F.data == "finish")
async def callback_finish(call: types.CallbackQuery, state: FSMContext):
    await state.set_state(WeatherStates.finished)
    await call.message.edit_reply_markup(reply_markup=None)
    await call.message.answer("Спасибо за использование бота! 👋\n"
                              "Чтобы начать заново, нажми /start")
    await call.answer()
    await state.clear()

@dp.message(WeatherStates.finished)
async def process_finished(message: types.Message):
    await message.answer("Диалог завершён. Нажми /start, чтобы начать заново.")

# --- Точка входа ---
async def main():
    logging.info("Бот запускается...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())