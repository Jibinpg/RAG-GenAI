import json
import os
import time

DATA_DIR = "data/raw"
os.makedirs(DATA_DIR, exist_ok=True)

# Synthetic data mimicking Renesas Community Forum
MOCK_POSTS = [
    {
        "url": "https://community.renesas.com/mcu-mpu/ra/f/forum/1001/ra6m5-ethernet-connection-issue",
        "title": "RA6M5 Ethernet Connection Issue with FSP 4.2.0",
        "content": "Question: I am trying to configure the Ethernet controller on the RA6M5 using FSP 4.2.0. I have enabled the r_ether module but I am not getting any link up status. The PHY is a KSZ8081. Has anyone seen this?\n\nVerified Answer: Make sure you have configured the Pmn pins correctly in the Pin Configuration tab. explicitly set the ETHER_MII/RMII mode. Also, check the reset pin logic for the PHY. The FSP driver assumes active low reset by default.",
        "scraped_at": time.time()
    },
    {
        "url": "https://community.renesas.com/mcu-mpu/ra/f/forum/1002/ra2e1-low-power-mode-current",
        "title": "High current consumption in Software Standby Mode RA2E1",
        "content": "Question: My RA2E1 is consuming about 500uA in Software Standby mode, but the datasheet says it should be much lower (< 1uA). I have disabled all clocks. What am I missing?\n\nAnswer: Check your unassigned pins. Floating input pins can oscillate and consume current. Configure all unused pins as 'Analog' mode or Output Low in the BSP tab under Pin Config.",
        "scraped_at": time.time()
    },
    {
        "url": "https://community.renesas.com/mcu-mpu/ra/f/forum/1003/fsp-printf-redirection",
        "title": "How to redirect printf to UART in e2 studio",
        "content": "Question: I want to use printf() to output debug messages to the SCI UART on my EK-RA6M4 board. How do I achieve this?\n\nAnswer: You need to add the 'Newlib' library support. 1. Go to project settings -> C/C++ Build -> Settings. 2. Under Linker, check '-u _printf_float' if needed. 3. In the FSP configuration, disable the Semihosting if you want UART. 4. You must implement the `_write` function to send characters to your configured SCI UART handle.",
        "scraped_at": time.time()
    },
    {
        "url": "https://community.renesas.com/mcu-mpu/rl78/f/forum/1004/rl78-g14-data-flash-access",
        "title": "Writing to Data Flash on RL78/G14",
        "content": "Question: I am getting an error when trying to write to the Data Flash library (FDL). The status returns 0x10.\n\nAnswer: Status 0x10 usually means protection error. Ensure that the FDL library is initialized and the frequency is set correctly matching your system clock. Also, check if the block is blank before writing. You must Erase before Write.",
        "scraped_at": time.time()
    },
    {
        "url": "https://community.renesas.com/automotive/rh850/f/forum/1005/rh850-can-fd-bitrate",
        "title": "RH850 CAN FD Bitrate Calculation",
        "content": "Question: I need to set 5Mbps data rate. My PCLK is 80MHz. What prescalers should I use?\n\nAnswer: For 5Mbps with 80MHz, you can use a BRP of 0 (divide by 1). Then set TSEG1=11 and TSEG2=4. Total TQ = 16. 80MHz / 16 = 5MHz. Ensure the sample point is compatible with your network (usually 75-80%).",
        "scraped_at": time.time()
    },
    {
        "url": "https://community.renesas.com/mcu-mpu/ra/f/forum/1006/ra2e1-power-measurement-kit",
        "title": "Measuring Power Consumption on RA2E1 EK",
        "content": "Question: I have the EK-RA2E1 board. How do I physically measure the MCU current consumption? Is there a jumper?\n\nVerified Answer: Yes, to measure the current consumption of the RA2E1 MCU specifically: 1. Remove jumper J16 (This isolates the MCU VCC). 2. Connect your ammeter in series across the J16 pins. 3. Ensure Sw5 is set to default. NOTE: Do not power the board via the debug USB if you want very precise low-current measurements; use an external supply on the VIN pin if possible to avoid noise.",
        "scraped_at": time.time()
    },
    {
        "url": "https://community.renesas.com/mcu-mpu/ra/f/forum/1007/ra4m1-gpt-pwm-output",
        "title": "Generating PWM with GPT on RA4M1",
        "content": "Question: I need to generate a 10kHz PWM signal on P102 using the GPT timer on RA4M1. FSP configuration seems complex.\n\nAnswer: In the FSP Stacks tab: 1. Add a New Stack -> Timers -> GPT. 2. In Properties, set the 'Channel' to the one mapped to P102 (Check datasheet, likely Channel 2 or 3). 3. Set Mode to 'PWM Sawtooth'. 4. Set Period to 100 microseconds (10kHz). 5. Set Duty Cycle to 50%. 6. IMPORTANT: You must call `R_GPT_Open()` and then `R_GPT_Start()` in your code.",
        "scraped_at": time.time()
    },
    {
        "url": "https://community.renesas.com/wireles-connectivity/bluetooth/f/forum/1008/da14531-sleep-mode",
        "title": "DA14531 Extended Sleep Mode Configuration",
        "content": "Question: My DA14531 is not entering extended sleep between advertising intervals. Current stays at 1mA.\n\nAnswer: Ensure you have defined `CFG_APP_GOTO_DEEP_SLEEP` or `CFG_APP_GOTO_EXT_SLEEP` in your user_config.h. Also, check that you are not holding any GPIOs high that leak current. The most common issue is the SPI flash not powering down; make sure to call `spi_flash_power_down()` before sleep.",
        "scraped_at": time.time()
    }
]

def generate_mock_data():
    output_path = os.path.join(DATA_DIR, "scraped_data.json")
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(MOCK_POSTS, f, indent=2)
    print(f"Generated {len(MOCK_POSTS)} mock entries at {output_path}")

if __name__ == "__main__":
    generate_mock_data()
