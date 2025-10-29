from machine import Pin, I2C, UART
from i2c_lcd import I2cLcd
import time

# Initialize I2C and LCD
i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=100000)
lcd = I2cLcd(i2c, 0x27, 2, 16)  # Replace with your LCD I2C address

# Initialize Sensors and Buzzer
pir_sensor = Pin(2, Pin.IN)       # PIR Sensor (GP2)
flame_sensor = Pin(3, Pin.IN)     # Flame Sensor (GP3)
buzzer = Pin(6, Pin.OUT)          # Buzzer (GP6)

# GSM Module via UART
uart = UART(1, baudrate=9600, tx=Pin(4), rx=Pin(5))  # TX=GP4, RX=GP5
phone_number = "+919360454833"  # Replace with your phone number

# Flags to prevent duplicate alerts
flame_alert_sent = False
motion_alert_sent = False

def send_sms(phone_number, message):
    """Send an SMS using the GSM module."""
    try:
        # Check if GSM module is ready
        uart.write('AT\r')
        time.sleep(1)
        response = uart.read()
        
        if not response or b'OK' not in response:
            print("GSM module not responding")
            return False
        
        # Set SMS text mode
        uart.write('AT+CMGF=1\r')
        time.sleep(1)
        
        # Send phone number to send the SMS to
        uart.write(f'AT+CMGS="{phone_number}"\r')
        time.sleep(1)
        
        # Send message
        uart.write(f'{message}\x1A')  # Use \x1A instead of bytes([26])
        time.sleep(3)
        
        # Check if the message was sent successfully
        response = uart.read()
        if response and b'+CMGS:' in response:
            print("SMS sent successfully")
            return True
        else:
            print("Failed to send SMS")
            return False
    
    except Exception as e:
        print(f"Error sending SMS: {e}")
        return False

def activate_buzzer(duration):
    """Turn on buzzer for a specific duration."""
    buzzer.on()
    time.sleep(duration)
    buzzer.off()

def clear_lcd():
    """Clear the LCD display."""
    lcd.clear()

# Debounce function to filter sensor noise
def debounce(pin, threshold=0.5):
    """Return True if the pin remains active for the given threshold time."""
    start_time = time.time()
    while time.time() - start_time < threshold:
        if pin.value() == 0:  # If the pin goes inactive, return False
            return False
        time.sleep(0.1)
    return True

# Main Program Loop
while True:
    
    if flame_sensor.value() == 1 and not flame_alert_sent:
        if debounce(flame_sensor):  # Debounce the flame sensor
            clear_lcd()
            lcd.putstr("🔥 Flame Detected!")
            print("🔥 Flame Detected!")
            activate_buzzer(2)  # Activate buzzer for 2 seconds
            send_sms(phone_number, "🔥 Flame detected in the crop area!")
            flame_alert_sent = True  # Prevent duplicate alerts
    
    elif flame_sensor.value() == 0:
        flame_alert_sent = False  # Reset alert flag when no flame is detected

    # Check PIR Sensor
    if pir_sensor.value() == 1 and not motion_alert_sent:
        if debounce(pir_sensor):  # Debounce the PIR sensor
            clear_lcd()
            lcd.putstr("🚨 Motion Detected!")
            print("🚨 Motion Detected!")
            activate_buzzer(3)  # Activate buzzer for 3 seconds
            send_sms(phone_number, "🚨 Motion detected in the crop area!")
            motion_alert_sent = True  # Prevent duplicate alerts
    
    elif pir_sensor.value() == 0:
        motion_alert_sent = False  # Reset alert flag when no motion is detected

    # No Alerts
    if flame_sensor.value() == 0 and pir_sensor.value() == 0:
        clear_lcd()
        lcd.putstr("System Active")
        lcd.move_to(0, 1)
        lcd.putstr("No Threats")
        print("System Active - No Threats")

    time.sleep(0.1)  