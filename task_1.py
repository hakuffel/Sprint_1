s_input = '1h 45m,360s,25m,30m 120s,2h 60s'

s_input = s_input.split(',')
minutes_count = 0

for time in s_input:
    time = time.replace(' ', '')
    if 'h' in time:
        hour = int(time.split('h')[0])
        minutes_count += hour * 60
        time = time.split('h')[1]

    if 'm' in time:
        min = int(time.split('m')[0])
        minutes_count += min
        time = time.split('m')[1]

    if 's' in time:
        sec = int(time.split('s')[0])
        minutes_count += sec // 60

print(minutes_count)