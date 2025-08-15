import json
from datetime import datetime
import zoneinfo
import string


def main():
    vehicleNumber = str(input("Enter the Vehicle Number: "))
    vehicleType = int(input("The Vehicle is: ",))
    ticket = vehicleEntryDetails(vehicleNumber,vehicleType)

def parkingSpaceAvailability():
    ...
def parkingDetails(parkingName = "Parking",maxAllowedVehicleType = 2, ):
    ...
    
def vehicleEntryInfo():...

def vehicleEntryDetails(vehicleNumber, vehicleType):
    vehicleNumber = vehicleNumber.upper()
    vehicleType = str(vehicleType)
    currentTimezone = zoneinfo.ZoneInfo("Asia/Kolkata")
    currentTime = datetime.now(currentTimezone)
    vehicleEntryTime = currentTime.strftime("(%d-%m-%Y) %H:%M:%S")
    
    newVehicleData = {
        "Vehicle Number ": vehicleNumber,
        "Vehicle Type": vehicleType,
        "Entry Time": vehicleEntryTime
        }   
    
    try:
        with open("vehicle_data.json", "r") as file:
         data = json.load(file)
    except FileNotFoundError:
        data = [] 
    
    data = [record for record in data if record["Vehicle Number"] != vehicleNumber]

    data.append(newVehicleData)

    with open("vehicle_data.json","w")as file:
        json.dump(data, file, indent = 4)
    return newVehicleData

def parkingRates():   
    ...
def parkingCharges(vehicleNumber,vehicleExitTime):
    with open('vehicleData.json','r') as file:
        vehicleData = json.load(file)
        if vehicleNumber == vehicleData["Vehicle Number"]:
            vehicleEntryTime = vehicleData["Entry Time"]
            vehicleType = vehicleData["Vehicle Type"]
    match vehicleType:
        case 2:
            totalParkingTime = vehicleExitTime - vehicleEntryTime 
            totalCharges = totalParkingTime

if __name__ == "__main__":
    main()