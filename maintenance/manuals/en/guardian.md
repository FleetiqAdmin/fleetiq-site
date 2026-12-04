# FLEETIQ · Guardian guide

## First connection

1. Park and locate the OBD-II port in the vehicle handbook. Use a classic Bluetooth ELM327 adapter compatible with the vehicle protocol. Plug it in and switch on the ignition as instructed. 2. Pair it in Android Bluetooth settings using the manufacturer’s code. 3. Select your vehicle, open Guardian and allow Nearby devices. Select the paired adapter and connect. Check the vehicle and connection status. If it is missing, check power, pairing and whether another app holds the connection. Stop recording and disconnect in Guardian before unplugging.

## Vehicle analysis and sensors

Open vehicle analysis and sensor preparation. Wait for the ECU capability pages, then check the detected protocol and vehicle-specific PID list. SUPPORTED means declared support, NOT_SUPPORTED means excluded by the ECU page, UNKNOWN means insufficient evidence, READ_FAILED means a read failed. A supported PID can temporarily be silent. Repeat analysis after changing adapter or ECU. Standard readings come from OBD. Manufacturer-specific functions require documentation and a matching identification.

## Diagnostics and live data

Start the vehicle check in Guardian. Read stored, pending and permanent codes separately. NO DATA means no usable reply arrived. In Live Data choose automatic selection or select available signals manually. For RPM, temperature, load, EGR, turbo or DPF, check unit, time and achieved rate. Raw readings, interpretations and Unavailable have distinct meanings. Requests are read-only. A missing channel or reply does not establish a fault. Use a technician for diagnosis.

In Guardian, open Sensors and compatibility for the selected vehicle. Tap the summary for ECU details, bitmaps and export. A quick check reads the essential signals again. A full analysis queries every eligible PID. In Live Data → Parameter settings, tap Show parameters. Each label identifies a valid reading, declared support or a failed read. You can inspect sensors with unknown support separately. Hide parameters retains your selection. Recording and stop controls are above the list.

## Setting up and saving a Performance run

In Guardian → Performance, enter total mass in kg including people and luggage. Choose automatic, GPS or OBD speed if available. For GPS allow location and wait for a recent fix. OBD speed may be rounded to whole km/h. Confirm level ground only when it matches the route. An assumed 0% slope carries uncertainty. Set up and secure the phone while parked, prepare sensors, check readiness and record only under safe, legal conditions. No particular RPM must be held. Once parked, tap Stop, wait for saving and open History to verify.

## Reading the peaks

The acceleration component describes the energy rate needed to gain speed. Total wheel power also includes modelled resistance. Engine power requires separate evidence. An observed peak may last less than a second if sampling permits. A validated peak meets timing and uncertainty criteria. Sustained power needs a separate stable window. Read the time and series type on the graph. A DSG shift can interrupt acceleration and change the RPM-to-speed ratio. Check the load delay and rejection reasons. Unavailable means insufficient evidence. 1 kW ≈ 1.36 metric hp.

## Three real sessions in November 2026

Nov 21: 25.38 kW / 34.50 metric hp. Nov 22: 42.03 kW / 57.15 hp. Nov 23: 60.90 kW / 82.80 hp. All three are observed acceleration-component peaks. No validated wheel points. On Nov 23 at 19.06 s and 79 km/h the estimated acceleration was 1.68 m/s². The component interval was 30.01–96.28 kW. Total wheel uncertainty at that instant was 66.44%. At 20.12 s a DIFFERENT point gave an estimated 100.61 hp at the wheels, interval 31.07–124.70 kW and uncertainty 68.51%, above the 40% limit. At the first peak the upper bounds on separation from load and RPM were 879 and 888 ms. Both exceeded the 650 ms limit for matching readings. Engine power remained unavailable. A dynamometer measures under controlled conditions.

Age is the elapsed time from the timestamp assigned to the speed reading until it was received. For OBD, Guardian uses the midpoint between request and reply. The ± value is half the round-trip time rounded up to the next whole millisecond. For GPS, timing comes from the location fix, with a default uncertainty of 50 ms when timing precision is unavailable. Matching RPM or load also takes into account the offset between readings and the uncertainty of the other signal.

## History, export and recovery

In Performance → History select the vehicle and session time. In Details check signal, source, unit, interval and rejection reason. CSV preserves observations and timing, PDF summarises results. Choose an Android destination and reopen the file. Missing data is not zero. If reads are sparse, check the actual rate and adapter connection. After a dropout, save available data, reconnect while parked and check History. Permissions are in Android Settings → Apps → FLEETIQ. Exports may contain identifiers. Choose the recipient carefully.

## Glossary

ECU: vehicle control unit. OBD: on-board diagnostics. PID: parameter identifier. DTC: diagnostic trouble code. CAN: vehicle data network. ELM327: interface between phone and OBD. RPM: revolutions per minute. kW and metric hp: power units. Nm: newton metre, a torque unit. EGR: exhaust gas recirculation. DPF: diesel particulate filter. DSG: dual-clutch transmission.

## Sparse readings and data quality

In CSV check the observation time, signal, source, value and unit. For a motion window compare the lower and upper bounds and the rejection reason in the report. Signals in one summary row can have different acquisition times. On November 23 RPM and OBD speed were each sampled at about 0.89 Hz, load at 0.36 Hz and pedal at 0.07 Hz. None of the ten windows had accepted synchronised load. Compare the adapter’s achieved rate with peak duration. On the Golf in the example, the ECU pages did not support torque PIDs 01 62, 01 63 and 01 8E. These readings cannot establish engine power.
