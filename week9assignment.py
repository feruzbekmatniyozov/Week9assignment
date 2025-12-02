def parse_config(config_string, required_settings):
    missing = []
    result = []

    if not config_string[-1] == ">":
        return "Error: Incomplete configuration."
    else:
        config_string = config_string.replace('>', '')
        parts = config_string.split('--')
        for setting in required_settings:
            found = False
            for part in parts:
                double_colon_i = part.index("::")
                key = part[:double_colon_i]
                value = part[double_colon_i+2:]
                if setting == key:
                    result.append(value)
                    found = True
                    break
            if not found:
                missing.append(setting)                
    if missing:
        return f"Error: Missing settings: {missing}"
    return result


# Test Case 1: Valid config
conf1 = "SSID::GuestNet--PASS::Secret123--IP::DHCP>"
req1 = ["SSID", "PASS", "IP"]
print(parse_config(conf1, req1))

# Test Case 2: Valid config but missing a setting
conf2 = "SSID::HomeWifi--CHANNEL::6>"
req2 = ["SSID", "PASS"]
print(parse_config(conf2, req2))

# Test Case 3: Invalid format (missing end bracket)
conf3 = "SSID::Office--PASS::Admin"
req3 = ["SSID"]
print(parse_config(conf3, req3))

# Test Case 4: Different order
conf4 = "TIMEOUT::30--PORT::8080--HOST::Localhost>"
req4 = ["HOST", "PORT", "TIMEOUT"]
print(parse_config(conf4, req4))