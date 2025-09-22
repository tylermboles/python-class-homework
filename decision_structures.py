speed = float(input("Enter your average speed: "))
speed_limit = float(input("Enter the speed limit: "))
distance = float(input("Enter your distance traveled (miles): "))

speed_time = distance/speed #hours
speed_limit_time = distance/speed_limit #hours

minutes_per_hour = 60

time_saved = (speed_limit_time - speed_time)*minutes_per_hour

if time_saved > 0:
    print(f'You saved {time_saved:.2f} minutes')
elif time_saved == 0:
    print("No time saved - good job driving at the speed limit!")
else:
    print ("You drove slower than the speed limit, so no time saved")
