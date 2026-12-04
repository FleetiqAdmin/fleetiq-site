# FLEETIQ · User manual · Business

## Plan and advertising

Personal Free lets you manage any number of vehicles without ads or a subscription. Personal Pro is optional. Personal Pro and Business are also ad-free. FLEETIQ does not track users for advertising.

## Licence and offline access

Business is distributed under contract. The administrator configures the organisation server, users, roles and devices. Check the licence, organisation and displayed expiry in Settings. After validation the signed grant permits up to 30 days offline, capped by its expiry. Online revalidation applies suspensions and revocations. Assigning new seats requires the licence server.

## First launch

Choose your language, read the plan terms and confirm if you accept. Open Vehicles, add the vehicle and save. Reopen its dossier and check its registration. Use More to reach Settings and help for your current plan.

## Mileage and corrections

Open the vehicle, select mileage entry, enter the date and odometer reading, then save. Reopen History and compare the entry with the vehicle dossier. If refused, compare the date with earlier and later readings. Correct the wrong entry in the history you are authorised to edit.

## Fuel, expenses and incidents

In the vehicle dossier open costs or fuel. Enter date, quantity and amount in the displayed units. Save and check currency and vehicle in History. Before adding an expense, check whether the document already created it. For a personal incident open Incidents, choose the vehicle, describe what happened and add the intended photo. Reopen the incident to check the file.

## Appointments and reminders

In the vehicle dossier open Appointments, choose the date and time, enter the work and save. Confirm the appointment in the list. To receive reminders enable Android notifications and check the date, time and time zone. Record completed work under Service.

## Vehicles

Open Vehicles, add or select the car, and check registration, VIN, powertrain and mileage. Retain original documents. Do not change a historical measurement to bypass validation.

## Documents and insurance/OCR

Select the vehicle, open Documents and add the policy. Attach a clear photo or PDF, wait for OCR, and check policy number, issuer, dates and premium. Correct uncertain fields manually. OCR does not establish legal validity. Tap Save and wait for the result. A positive premium must have exactly one linked expense; the document and expense are saved atomically. The attachment is retained separately. After an error or restart, check the document, attachment and expense before retrying. Do not erase application data.

## Maintenance and costs

Record actual work with date, mileage, parts, labour and invoice. Configure the maintenance schedule and workshop appointment separately. Check the currency and source of expenses, refuelling and electric charging. Changing a local interval does not reset the ECU. Grant Android notification permission separately; the system may delay reminders.

## Reports and files

Use the export available in the active module and plan. Choose a destination in the Android picker, wait for success, and open the document. If export fails, check storage and retry; an incomplete file may remain. Keep a verified backup before restore. Do not bypass authorization or reconciliation blocks by changing sync mode.

## Language

Choose ro, en, de, fr, it or es in Settings. Generated interpretations and new exports use the selected language. Your notes, DTC codes, CALID/CVN, ECU identifiers, raw replies and original measurements remain source data. Existing exported PDFs are not rewritten. Inspect long documents visually and report the page and message when a translation is wrong.

## Deletion and recovery

open the vehicle and choose Delete. The preview changes no data. Review the counts and types of local and protected records before confirming. Original files are retained. Personal Pro local deletion preserves Business history protection; selecting a local plan cannot authorize SERVER mode. Personal authority for synchronized deletion is unavailable, so that operation remains blocked. Do not change the plan or erase synchronization state to bypass a refusal.

## History and Service: asynchronous loading

Open the vehicle dossier and select Full history or Service. A loading indicator follows the actual read; you can switch tabs or go back. The first 64 records appear after loading. Use Load more for the next batch. History filters apply to the entire snapshot, not just the first 64 rows.

If reading fails or exceeds 20 seconds, an error offers Retry. If synchronization is using the database, wait for it to finish and retry. Keep the outbox, sync state and application data. Returning from the background reloads the data. Original records, documents and edit/open actions remain available according to the plan permissions.

## Organisation and contractual records

In Settings check the organisation, licence server and operational server before the first sync. The administrator manages users, roles, devices, document access and backups. Each seat is assigned to an authorised user. For a replaced device or a full allocation, reconnect and ask the administrator to reassign it. Sync and ERP export may transfer organisation records to configured systems. Check the destination, identifiers and preview before confirming. Price, term, support and agreed services are governed by the signed contract.
