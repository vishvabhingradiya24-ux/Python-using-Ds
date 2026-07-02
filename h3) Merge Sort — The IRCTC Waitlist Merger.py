mobile_app_waitlist = [2, 5, 8, 11]
railway_counter_waitlist = [1, 3, 7, 9, 10]

merged_list = []
i = 0
j = 0

while i < len(mobile_app_waitlist) and j < len(railway_counter_waitlist):
    if mobile_app_waitlist[i] <= railway_counter_waitlist[j]:
        merged_list.append(mobile_app_waitlist[i])
        i += 1
    else:
        merged_list.append(railway_counter_waitlist[j])
        j += 1

while i < len(mobile_app_waitlist):
    merged_list.append(mobile_app_waitlist[i])
    i += 1

while j < len(railway_counter_waitlist):
    merged_list.append(railway_counter_waitlist[j])
    j += 1

print(merged_list)