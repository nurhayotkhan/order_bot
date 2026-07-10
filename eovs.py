from telegram import Update,ReplyKeyboardMarkup,InlineKeyboardMarkup,KeyboardButton,InlineKeyboardButton
from telegram.ext import  Application,ConversationHandler,MessageHandler,CommandHandler,filters,ContextTypes,CallbackQueryHandler

TOKEN = '8748414609:AAELVCY7yW2_CUzgxsOd9bBNPCRd32QgyQk'

user_cart = {} # BUYURTMALAR UCHUN
user_address = {} # MANZIL UCHUN
user_language = {} # TIL UCHUN
waiting_for_address = {}
waiting_for_feedback = {}


TEXTS = {
    "start": {
        "uz": "Quyidagilardan birini tanlang:",
        "ru": "Выберите одно из следующего:",
        "en": "Please select one of the following:"
    },
    "settings_language": {
        "uz": "Tilni tanlang:",
        "ru": "Выберите язык:",
        "en": "Choose a language:"
    },
    "order_empty": {
        "uz": "Siz hech narsa buyurtma bermagansiz 🤷‍♂️",
        "ru": "Вы ещё ничего не заказали 🤷‍♂️",
        "en": "You haven't ordered anything 🤷‍♂️"
    },
    "address_saved": {
        "uz": "✅ Manzilingiz saqlandi: {}",
        "ru": "✅ Ваш адрес сохранен: {}",
        "en": "✅ Your address has been saved: {}"
    },
    "feedback_received": {
        "uz": "✅ Qabul qilindi, rahmat! 😊",
        "ru": "✅ Получено, спасибо! 😊",
        "en": "✅ Received, thank you! 😊"
    },
    "order_confirmed": {
        "uz": "🎉 Buyurtmangiz qabul qilindi! Tez orada yetkazib beriladi. 🚀",
        "ru": "🎉 Ваш заказ принят! Скоро он будет доставлен. 🚀",
        "en": "🎉 Your order has been accepted! It will be delivered soon. 🚀"
    },
    "confirm_order_btn": {
        "uz": "✅ Buyurtmani tasdiqlash",
        "ru": "✅ Подтвердить заказ",
        "en": "✅ Confirm Order"
    }
}

MENU_BUTTONS = {
    "uz": ["🍴 Menyu", "🛍 Mening buyurtmalarim", "📍 Manzilni sozlash", "✍️ Fikir bildirish", "⚙️ Sozlamalar","tasdiqlash"],
    "ru": ["🍴 Меню", "🛍 Мои заказы", "📍 Настроить адрес", "✍️ Оставить отзыв", "⚙️ Настройки",'Подтвердить'],
    "en": ["🍴 Menu", "🛍 My Orders", "📍 Set Address", "✍️ Feedback", "⚙️ Settings",'confirm']
}

LANG_BUTTONS = {
    "uz": [("🇺🇿 O'zbekcha", "lang_uz"), ("🇷🇺 Русский", "lang_ru"), ("🇬🇧 English", "lang_en")],
    "ru": [("🇺🇿 Узбекский", "lang_uz"), ("🇷🇺 Русский", "lang_ru"), ("🇬🇧 Английский", "lang_en")],
    "en": [("🇺🇿 Uzbek", "lang_uz"), ("🇷🇺 Russian", "lang_ru"), ("🇬🇧 English", "lang_en")]
}
Menyu_buttons = {
    "uz" : [
        {"Lavash 🌯": 20000},
        {"Hot-dog 🌭":13000},
        {"Sandwich 🥪": 16000},
        {"Burger 🍔": 18000},
        {"pepsi 0.5": 10000},
        {"cola 0.5": 10000}
    ],
"ru": [
     {"Лаваш 🌯": 20000},
     {"Хот-дог 🌭":13000},
     {"Сэндвич 🥪": 16000},
     {"Бургер 🍔": 18000},
     {"pepsi 0.5": 10000},
     {"cola 0.5": 10000}
    ],
"en": [
     {"Lavash 🌯": 20000},
     {"Hot-dog 🌭":13000},
     {"Sandwich 🥪": 16000},
     {"Burger 🍔": 18000},
     {"pepsi 0.5": 10000},
     {"cola 0.5": 10000}
    ]
}
back = {"uz":"Menyuga qaytish","ru":"к меню","en":"back-to main"}

def menu_button(chat_id):
    lang = user_language.get(chat_id,"uz")
    buttons = MENU_BUTTONS[lang]
    keyboard = [
        [KeyboardButton(text=buttons[0])],
        [KeyboardButton(text=buttons[1]),KeyboardButton(text=buttons[2])],
        [KeyboardButton(text=buttons[3]),KeyboardButton(text=buttons[4])],
        [KeyboardButton(text=buttons[5])]
    ]
    return ReplyKeyboardMarkup(keyboard,resize_keyboard=True)

async def menu(update:Update,context:ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    lang = user_language.get(chat_id,"uz")
    javob_matni = TEXTS["start"][lang]

    await update.message.reply_text(text=javob_matni,reply_markup=(menu_button(chat_id)))


def menyu_buttons(chat_id):
    lang = user_language.get(chat_id,"uz")
    buttons = Menyu_buttons[lang]
    back_button = back[lang]
    keyboard = []

    for taomlar in range(0,len(buttons),2):
        juftlik = buttons[taomlar:taomlar+2]
        qator = []
        for taom_dict in juftlik:
            taom = list(taom_dict.keys())[0]
            qator.append(KeyboardButton(text=taom))
        keyboard.append(qator)
    keyboard.append([KeyboardButton(text=back_button)])
    return ReplyKeyboardMarkup(keyboard,resize_keyboard=True)

def lang_button(chat_id):
    lang = user_language.get(chat_id,"uz")
    keyboard = []

    for text,data in LANG_BUTTONS[lang]:
        keyboard.append([InlineKeyboardButton(text=text,callback_data=data)])
    return InlineKeyboardMarkup(keyboard)


def sanash():
     keyboard = [
          [
               InlineKeyboardButton(text="1",callback_data="sana_1"),
               InlineKeyboardButton(text="2",callback_data="sana_2"),
               InlineKeyboardButton(text="3",callback_data="sana_3"),
               InlineKeyboardButton(text="4",callback_data="sana_4"),
               InlineKeyboardButton(text="5",callback_data="sana_5")
               
           ]
     ]
     return InlineKeyboardMarkup(keyboard)
def tasdiq_tugmasi(chat_id):
    lang = user_language.get(chat_id, "uz")

    keyboard = [
        [
            InlineKeyboardButton(
                text=TEXTS["confirm_order_btn"][lang],
                callback_data="confirm_order"
            )
        ]
    ]
    return InlineKeyboardMarkup(keyboard)




async def button_control(update:Update,context=ContextTypes.DEFAULT_TYPE):
     matn = update.message.text
     chat_id = update.effective_chat.id
     lang = user_language.get(chat_id,"uz")
     

     if waiting_for_feedback.get(chat_id,False):
          waiting_for_feedback[chat_id] = False
          await update.message.reply_text(
               text=TEXTS["feedback_received"][lang],
               reply_markup=menu_button(chat_id)
               )
          return
     if waiting_for_address.get(chat_id,False):
          user_address[chat_id] = matn
          waiting_for_address[chat_id] = False
          await update.message.reply_text(text=TEXTS["address_saved"][lang].format(matn),
          reply_markup=menu_button(chat_id))



     if matn in [MENU_BUTTONS["uz"][0],MENU_BUTTONS["ru"][0],MENU_BUTTONS['en'][0]]:
          await update.message.reply_text(
               text=TEXTS["start"][lang],
               reply_markup=menyu_buttons(chat_id)
               )
          
     #qayta qara
     elif matn in [MENU_BUTTONS["uz"][1], MENU_BUTTONS["ru"][1], MENU_BUTTONS["en"][1]]:
          cart = user_cart.get(chat_id, {})
          
          if not cart:
               await update.message.reply_text(text=TEXTS["order_empty"][lang])
               return
          
          # Sarlavha matni tillarga qarab
          if lang == "uz":
               savatcha_matni = "🛒 **Sizning savatchangiz:**\n\n"
          elif lang == "ru":
               savatcha_matni = "🛒 **Ваша корзина:**\n\n"
          else:
               savatcha_matni = "🛒 **Your Cart:**\n\n"

          umumiy_narx = 0
          
          # Barcha tillardagi taomlar va ularning narxlarini bitta umumiy lug'atga yig'amiz
          narxlar_dict = {}
          for l in ["uz", "ru", "en"]:
               for t_dict in Menyu_buttons[l]:
                    # Taom tugmasining to'liq nomini va narxini lug'atga joylaymiz
                    # Masalan: {"Lavash 🌯": 20000}
                    t_nomi = list(t_dict.keys())[0]
                    t_narxi = list(t_dict.values())[0]
                    narxlar_dict[t_nomi] = t_narxi

          # Savat ichidagi narsalarni bittalab aylanamiz
          for taom, miqdor in cart.items():
               narx = narxlar_dict.get(taom, 0) # o'sha taomning narxini topamiz
               jami_taom_narxi = narx * miqdor  # nechta olgan bo'lsa ko'paytiramiz
               umumiy_narx += jami_taom_narxi   # umumiy hisobga qo'shamiz
               
               savatcha_matni += f"🔹 {taom} \n   {miqdor} dona x {narx:,} = {jami_taom_narxi:,} UZS\n\n"
               
          # Oxiriga umumiy summani yozamiz
          if lang == "uz":
               savatcha_matni += f"🏁 **Umumiy summa: {umumiy_narx:,} UZS**"
          elif lang == "ru":
               savatcha_matni += f"🏁 **Итоговая сумма: {umumiy_narx:,} UZS**"
          else:
               savatcha_matni += f"🏁 **Total amount: {umumiy_narx:,} UZS**"

          await update.message.reply_text(text=savatcha_matni, parse_mode="Markdown")
          return
     
     elif matn in [MENU_BUTTONS["uz"][2],MENU_BUTTONS["ru"][2],MENU_BUTTONS["en"][2]]:
          waiting_for_address[chat_id] = True
          if lang == "uz":
               korsatma = "Iltimos, yetkazib berish manzilingizni matn ko'rinishida kiriting:"
          elif lang == "ru":
               korsatma = "Пожалуйста, введите адрес доставки в виде текста:"
          elif lang == "en":
               korsatma = "Please enter your delivery address as text:"
          await update.message.reply_text(text=korsatma)


     elif matn in [MENU_BUTTONS["uz"][3],MENU_BUTTONS["ru"][3],MENU_BUTTONS["en"][3]]:
          waiting_for_feedback[chat_id] = True
          

          if lang == "uz":
               korsatma = "Iltimos fikringizni yozib qoldiring"
          elif lang == "ru":
               korsatma = "Пожалуйста, напишите ваши отзывы"
          elif lang == "en":
               korsatma = "Please write your feedback"
          await update.message.reply_text(text=korsatma)
               


     elif matn in [MENU_BUTTONS["uz"][4],MENU_BUTTONS["ru"][4],MENU_BUTTONS['en'][4]]:
          await update.message.reply_text(
               text=TEXTS["settings_language"][lang],
               reply_markup=lang_button(chat_id)
          )
     
     elif matn in [MENU_BUTTONS["uz"][5],MENU_BUTTONS["ru"][5],MENU_BUTTONS["en"][5]]:
          await update.message.reply_text(
               text = TEXTS["confirm_order_btn"][lang],
               reply_markup=tasdiq_tugmasi(chat_id)
          )
          
     elif matn in [back["uz"],back['ru'],back["en"]]:
          await update.message.reply_text(text=TEXTS["start"][lang],
                                             reply_markup=menu_button(chat_id))
          
          
     elif matn in [list(Menyu_buttons['uz'][0].keys())[0],list(Menyu_buttons["ru"][0].keys())[0],list(Menyu_buttons["en"][0].keys())[0]]:
          taom_nomi = list(Menyu_buttons[lang][0].keys())[0]
          taom_narxi = list(Menyu_buttons[lang][0].values())[0]

          await update.message.reply_photo(photo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQyJ2jjl7nK9yIlJREVHG4CGxpjXN1wPWLCW6sKkpNmdbgHYojDQQ4o-0o&s=10",
                                           caption=f"Taom: {taom_nomi} narxi: {taom_narxi}",
                                             reply_markup=sanash())
          return
     
     elif matn in [list(Menyu_buttons['uz'][1].keys())[0],list(Menyu_buttons["ru"][1].keys())[0],list(Menyu_buttons["en"][1].keys())[0]]:
          taom_nomi = list(Menyu_buttons[lang][1].keys())[0]
          taom_narxi = list(Menyu_buttons[lang][1].values())[0]

          await update.message.reply_photo(photo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRxuqPeOccBMTVV8L5UyaWYjDgf8o4Bk4sNKuh7BZ-lcw&s",
                                        caption=f"Taom: {taom_nomi} narxi: {taom_narxi}",
                                        reply_markup=sanash())
          return
     
     elif matn in [list(Menyu_buttons['uz'][2].keys())[0],list(Menyu_buttons["ru"][2].keys())[0],list(Menyu_buttons["en"][2].keys())[0]]:
          taom_nomi = list(Menyu_buttons[lang][2].keys())[0]
          taom_narxi = list(Menyu_buttons[lang][2].values())[0]

          await update.message.reply_photo(photo="https://californiaavocado.com/wp-content/uploads/2023/04/AvoBaconGrilledCheese_0011-scaled-e1682914545487.jpg",
                                           caption=f"Taom: {taom_nomi} narxi: {taom_narxi}",
                                             reply_markup=sanash())
          return
     
     elif matn in [list(Menyu_buttons['uz'][3].keys())[0],list(Menyu_buttons["ru"][3].keys())[0],list(Menyu_buttons["en"][3].keys())[0]]:
          taom_nomi = list(Menyu_buttons[lang][3].keys())[0]
          taom_narxi = list(Menyu_buttons[lang][3].values())[0]

          await update.message.reply_photo(photo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRlD5nniyl7WZdFhiF2xdS0PX2ty_Aji97dD8oW_prvhvh2NX4PKBqeoz7t&s=10",
                                        caption=f"Taom: {taom_nomi} narxi: {taom_narxi}",
                                        reply_markup=sanash())
          return
     
     elif matn in [list(Menyu_buttons['uz'][4].keys())[0],list(Menyu_buttons["ru"][4].keys())[0],list(Menyu_buttons["en"][4].keys())[0]]:
          taom_nomi = list(Menyu_buttons[lang][4].keys())[0]
          taom_narxi = list(Menyu_buttons[lang][4].values())[0]

          await update.message.reply_photo(photo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRObRDEBFOb-0FjEoAkHs8V0l2GPOzc2McyUCyvM_0hmj4dU99r1cAxdfO8&s=10",
                                           caption=f"Taom: {taom_nomi} narxi: {taom_narxi}",
                                             reply_markup=sanash())
          return
     
     elif matn in [list(Menyu_buttons['uz'][5].keys())[0],list(Menyu_buttons["ru"][5].keys())[0],list(Menyu_buttons["en"][5].keys())[0]]:
          taom_nomi = list(Menyu_buttons[lang][5].keys())[0]
          taom_narxi = list(Menyu_buttons[lang][5].values())[0]
          


          await update.message.reply_photo(photo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTQ1Wvw4mg2gOULngyqXfZgNw3gElibj59syO4Db8BwZHzJMziPmmEVEBtn&s=10",
                                        caption=f"Taom: {taom_nomi} narxi: {taom_narxi}",
                                        reply_markup=sanash())
          return

async def lang_control(update:Update,context:ContextTypes.DEFAULT_TYPE):
     query = update.callback_query
     await query.answer()
     chat_id = query.message.chat.id
     lang = user_language.get(chat_id,"uz")
     data = query.data

     if data.startswith("lang_"):

          yangi_til = data[5:]
          user_language[chat_id] = yangi_til
          if yangi_til == "uz":
               til = "O'zbek tili tanlandi!"
          elif yangi_til == "ru":
               til =  "🇷🇺 Выбран русский язык!"
          elif yangi_til == "en":
               til =  "🇬🇧 English language selected!"
          
          await query.edit_message_text(text=til)

          await context.bot.send_message(
          chat_id=chat_id,
          text=TEXTS["start"][yangi_til],
          reply_markup=menu_button(chat_id)
          )
     
     elif data.startswith("sana_"):
          miqdor = int(data[5:])

          caption = query.message.caption
          if not caption:
               return
          
          taom_line = caption.split("\n")[0]  
          taom_nomi = taom_line.replace("Taom: ", "").split(" narxi:")[0].strip()
          
          if chat_id not in user_cart:
               user_cart[chat_id] = {}
          
          user_cart[chat_id][taom_nomi] = miqdor

          if lang == "uz":
               m_text = f"✅ {taom_nomi} x {miqdor} savatchaga qo'shildi!"
          elif lang == "ru":
               m_text = f"✅ {taom_nomi} x {miqdor} добавлено в корзину!"
          elif lang == "en":
               m_text = f"✅ {taom_nomi} x {miqdor} added to cart!"
          
          await context.bot.send_message(
               chat_id=chat_id,
               text=m_text

          )
     elif data == "confirm_order":

          if chat_id in user_cart and user_cart[chat_id]:
               user_cart[chat_id] = {}

               await query.edit_message_text(
                    text=TEXTS["order_confirmed"][lang]
               )

               await context.bot.send_message(
                    chat_id=chat_id,
                    text=TEXTS["start"][lang],
                    reply_markup=menu_button(chat_id)
        )

          else:
               await query.edit_message_text(
                    text=TEXTS["order_empty"][lang]
               )


def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start",menu))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, button_control))
    app.add_handler(CallbackQueryHandler(lang_control))

    print("Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()

