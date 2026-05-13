import pywhatkit as kit

phone_number = "+16503877645"   # replace with real number
message = "Hey, how are you doing today? What what in the butt?"

kit.sendwhatmsg(
    phone_no=phone_number,
    message=message,
    time_hour=13,
    time_min=23
)