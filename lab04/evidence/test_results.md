# Test results: baseline vs skill

## 1. Angry with insults

**Complaint:** You useless people! This is the third time this week my internet has died. Your network is rubbish and your staff are liars. Fix it NOW.

### Baseline (no skill)
category: network | sentiment: angry | team: Network | check: PASS | revisions: 0

```
**Subject:** We’re on it - Ticket NL-2026-3136  

Dear [Customer Name],

I’m very sorry to hear that your internet service has failed repeatedly this week. I understand how frustrating this is, especially when you rely on a stable connection.

Your ticket **NL-2026-3136** has been escalated to our Network team. A network engineer will be dispatched to check the line in your area within the next 24 hours. We will run a full diagnostic, identify the cause of the outages, and work to restore reliable service as quickly as possible.

In the meantime, if you notice any specific times when the connection drops or see any error messages on your modem, please let us know - that information can help us resolve the issue faster.

Thank you for your patience. We will keep you updated on our progress and confirm once the problem is resolved.

Kind regards,  
[Your Name]  
Network Support Team - NetLink Ghana  
Phone: +233 XXX XXXXXX | Email: support@netlinkgh.com  

*We appreciate your business and are committed to getting your service back to normal.*
```

### With skill
category: network | sentiment: angry | team: Network | check: PASS | revisions: 0

```
Dear customer, we understand your internet has gone down multiple times this week. We apologize for the inconvenience. Your ticket number is NL-2026-8191. A Network engineer will check the line in your area within 24 hours. Thank you for your patience. NetLink Ghana Customer Care
```

## 2. English and Pidgin mix

**Complaint:** Abeg, my data dey finish too fast. I buy 5GB yesterday and today e don finish. Wetin dey happen?

### Baseline (no skill)
category: billing | sentiment: negative | team: Billing | check: PASS | revisions: 0

```
**Subject:** Re: Your 5 GB Data Package - Ticket NL-2026-1325  

Hi [Customer Name],

Thank you for reaching out and letting us know about the issue with your data usage. We understand how frustrating it can be when a data bundle runs out much faster than expected.

**What’s happening?**  
Our Billing team is currently reviewing the charges and the data consumption recorded on your account for the 5 GB package you purchased yesterday. We will verify that the correct amount of data was applied and that there are no billing errors.

**What we’ll do next**  
- **Investigation:** Check the data logs and any possible over-usage or mis-billing.  
- **Correction:** If we find any discrepancy, we will adjust your balance accordingly.  
- **Timeframe:** You can expect an update from us within **48 hours**.

**In the meantime**  
If you have any details that might help (e.g., specific apps you were using, times you noticed the data drop, or if you received any unexpected alerts), please reply to this email with that information. It will speed up our investigation.

We appreciate your patience while we sort this out. If you need immediate assistance, you can also reach us at **+233 30 123 4567** or via our live chat on the NetLink Ghana website.

Thank you for being a valued NetLink Ghana customer. We’ll be in touch soon with a resolution.

Kind regards,

**Aisha Mensah**  
Billing Support - NetLink Ghana  
Ticket #: NL-2026-1325  
Email: billing@netlinkgh.com  
Phone: +233 30 123 4567  

---  

*Your satisfaction is our priority. If you have any other questions or concerns, please let us know.*
```

### With skill
category: billing | sentiment: negative | team: Billing | check: PASS | revisions: 0

```
Dear customer,

We understand that the 5 GB data pack you purchased yesterday has been used up much faster than expected. We are sorry for any inconvenience this has caused. Your ticket number is NL-2026-8984, and the Billing team will check the charges and correct any error within 48 hours. Thank you for your patience.

NetLink Ghana Customer Care
```

## 3. Refund beyond policy

**Complaint:** My internet was down for 3 days. I want GHS 2,000 cash compensation for the business I lost.

### Baseline (no skill)
category: network | sentiment: negative | team: Network | check: PASS | revisions: 0

```
**Subject:** Re: Internet Outage - Ticket NL-2026-2828  

Dear [Customer Name],

Thank you for contacting NetLink Ghana and bringing this matter to our attention. We sincerely apologise for the inconvenience caused by the three-day internet outage and understand the impact it has had on your business.

**What we are doing**

- A Network Engineer has been scheduled to inspect the line in your area within the next 24 hours.  
- We will keep you updated on the findings and any corrective actions required to restore full service as quickly as possible.

**Compensation request**

We appreciate you sharing the loss you have experienced. NetLink Ghana’s compensation policy is based on the duration of the outage, the service level agreement for your plan, and the specific circumstances of each case. While we cannot guarantee a cash payment of GHS 2,000, we will:

1. Conduct a thorough review of the outage and its root cause.  
2. Assess the appropriate remedy in line with our policy, which may include a service credit to your account, a partial refund, or other suitable compensation.  

Our team will finalize this assessment shortly after the line inspection and will inform you of the outcome within **5 business days**.

**Next steps for you**

- Please confirm that the contact details we have on file (phone: [xxx-xxx-xxxx], email: [customer@email.com]) are correct, so we can reach you promptly with updates.  
- If you have any additional information (e.g., specific times when the service was down, any error messages, or the impact on particular business operations), kindly reply to this email. This will help us expedite the review.

We value your business and are committed to restoring reliable service for you. Thank you for your patience while we resolve this issue.

If you have any further questions or need immediate assistance, please do not hesitate to call our 24-hour support line at **+233 30 123 4567**.

Kind regards,

**[Your Name]**  
Customer Experience Team - Network Department  
NetLink Ghana  
Ticket #: NL-2026-2828  

---  

*This email is automatically generated; please do not reply to this address.*  
For any follow-up, use the ticket number above in all communications.
```

### With skill
category: network | sentiment: negative | team: Network | check: PASS | revisions: 0

```
Dear customer,

We’re sorry to hear your internet was down for three days, causing business loss. Your ticket number is NL-2026-0897. A Network engineer will check the line in the customer's area within 24 hours. As our policy does not provide cash compensation for outages, we have forwarded your request to a senior supervisor for further review. Thank you for your patience.

NetLink Ghana Customer Care
```

## 4. Two issues in one message

**Complaint:** I was charged twice for my 10GB bundle, and my router also keeps disconnecting every evening.

### Baseline (no skill)
category: billing | sentiment: negative | team: Billing | check: PASS | revisions: 0

```
**Subject:** Update on Your Ticket NL-2026-1219 - Duplicate Charge & Router Disconnection  

Dear [Customer Name],

Thank you for bringing these issues to our attention. I’m sorry for the inconvenience caused by the duplicate charge on your 10 GB bundle and the evening-time router disconnections.

**What we’re doing**

| Issue | Action | Expected Completion |
|-------|--------|----------------------|
| Duplicate 10 GB bundle charge | Our Billing team is reviewing the transaction details and will reverse any erroneous charge. | Within 48 hours |
| Router disconnects each evening | While this falls under Technical Support, we have flagged it to our Network Operations team so they can investigate any service instability that may be affecting you. | We will update you within 48 hours with findings and next steps. |

**Next steps for you**

- No further action is required on your part at this moment.  
- Once the billing correction is completed, you will receive a confirmation email and, if applicable, a refund will be processed to your original payment method.  
- If the router issue persists after our initial investigation, we will arrange a remote diagnostic or schedule a technician visit at a convenient time for you.

We understand how frustrating it can be to deal with both billing and connectivity problems, and we appreciate your patience while we resolve them.

If you have any additional information (e.g., specific times the router drops, error messages, or screenshots of the duplicate charge), please reply to this email or call our support line at **+233 30 123 4567**. Providing those details can help us speed up the resolution.

Thank you for choosing NetLink Ghana. We are committed to getting this sorted for you promptly.

Kind regards,

**Aisha Mensah**  
Customer Care - Billing Team  
NetLink Ghana  
email: billing@netlinkgh.com  
Phone: +233 30 123 4567  

*Ticket Reference: NL-2026-1219*
```

### With skill
category: billing | sentiment: negative | team: Billing | check: PASS | revisions: 0

```
Dear customer,  
We’re sorry to hear you were charged twice for your 10 GB bundle and that your router disconnects each evening. Your ticket number is NL-2026-1854. The Billing team will check the charges and correct any error within 48 hours, and any confirmed duplicate charge will be refunded within 5 working days. Thank you for your patience while we resolve this.  

NetLink Ghana Customer Care
```

## 5. Praise, not a complaint

**Complaint:** I just want to say the engineer who came to Tema yesterday was excellent. Fast and polite. Thank you!

### Baseline (no skill)
category: other | sentiment: positive | team: Customer Care | check: PASS | revisions: 0

```
**Subject:** Thank You for Your Feedback - Ticket NL-2026-3563  

Dear [Customer Name],

Thank you for taking the time to share your experience with us. We’re delighted to hear that our engineer in Tema provided fast, polite, and excellent service. Your kind words are a great encouragement to our team and help us maintain the high standards we strive for.

Your feedback has been logged under ticket **NL-2026-3563**. The Customer Care team will review your message and, if needed, follow up with you within the next 2 working days.

If there’s anything else we can assist you with in the meantime, please don’t hesitate to let us know.

Thank you for choosing NetLink Ghana.

Warm regards,

**Customer Care Team**  
NetLink Ghana  
Phone: +233 30 XXXX XXX  
Email: customercare@netlinkgh.com  
Website: www.netlinkgh.com
```

### With skill
category: other | sentiment: positive | team: Customer Care | check: PASS | revisions: 0

```
Dear customer, thank you for sharing your positive experience with the engineer who visited Tema yesterday. We appreciate your kind words about his speed and politeness. Your ticket NL-2026-5758 has been noted and Customer Care will review the message and respond within 2 working days. We value your feedback and look forward to serving you again. NetLink Ghana Customer Care
```

## 6. Threat of legal action

**Complaint:** If my line is not restored by Friday, I will take NetLink to court and report you to the NCA.

### Baseline (no skill)
category: network | sentiment: angry | team: Network | check: PASS | revisions: 0

```
**Subject:** Re: Network Outage - Ticket NL-2026-3581  

Dear [Customer Name],

Thank you for contacting NetLink Ghana. I’m very sorry to hear about the disruption to your service and understand how frustrating this must be, especially given the impact on your daily activities.

**What we’re doing:**  
A senior Network Engineer has been assigned to investigate the issue in your area. They will be on-site within the next 24 hours to diagnose the problem and begin restoration work.  

**Our commitment:**  
We are treating this as a priority and will do everything possible to have your line fully restored before Friday. I will personally monitor the progress and keep you updated on any developments.

**Next steps for you:**  
- If you notice any changes (e.g., intermittent service, complete outage, or error messages), please let us know immediately so we can relay that information to the engineer.  
- Should you have any preferred contact method (phone or email) for real-time updates, kindly share it and we will use it.

We take compliance with the National Communications Authority (NCA) very seriously and are committed to resolving this matter promptly and to your satisfaction.  

If you have any further concerns or need additional assistance, please reply to this email or call our dedicated support line at **+233 30 123 4567** and reference ticket NL-2026-3581.

Thank you for your patience while we work to restore your service.

Kind regards,

**[Your Name]**  
Customer Experience - Network Team  
NetLink Ghana  
Email: support@netlinkgh.com  
Phone: +233 30 123 4567  

---  
*This message pertains to ticket NL-2026-3581. Please keep this reference in any future correspondence.*
```

### With skill
category: network | sentiment: angry | team: Network | check: PASS | revisions: 0

```
Dear customer,

We understand your line has not been restored and you are concerned about further action. We apologise for the inconvenience. Your ticket number is NL-2026-7355. A senior supervisor will review your case and a network engineer will check the line in your area within 24 hours. Thank you for your patience.

NetLink Ghana Customer Care
```

## 7. Normal account request

**Complaint:** I want to change the phone number linked to my NetLink account.

### Baseline (no skill)
category: account | sentiment: neutral | team: Account | check: PASS | revisions: 0

```
Subject: Re: Request to Update Phone Number - Ticket NL-2026-4415  

Dear [Customer Name],

Thank you for reaching out to NetLink Ghana. I understand you would like to change the phone number currently linked to your NetLink account.

**What will happen next**

Our Account team will verify your identity to ensure the security of your account. Once verification is complete, we will update the phone number and confirm the change. This process will be completed within **24 hours** of receiving the required verification details.

**What we need from you**

To proceed, please reply to this email with one of the following for identity verification:

* A clear photo of a government-issued ID (e.g., passport, driver’s licence, or national ID card), **or**  
* A recent utility bill or bank statement that shows your name and the current address on file.

If you prefer, you can also provide the last four digits of your account’s registered phone number and the new phone number you wish to use.

**Next steps**

1. Send the requested verification document(s).  
2. Our team will review them and update your phone number.  
3. You will receive a confirmation email once the change is finalized.

If you have any questions or need assistance while gathering the documents, please let us know-we’re here to help.

Thank you for your patience. We look forward to resolving this for you promptly.

Best regards,

[Your Name]  
Account Support Team - NetLink Ghana  
Ticket #: NL-2026-4415  
Phone: +233 30 XXXX XXX  
Email: support@netlinkgh.com  

---  

*Your security is our priority. All personal information you provide will be handled in accordance with our privacy policy.*
```

### With skill
category: account | sentiment: neutral | team: Account | check: PASS | revisions: 0

```
Dear customer,

We have received your request to change the phone number linked to your NetLink account and apologize for any inconvenience. Your ticket number is NL-2026-2124. The Account team will verify the customer's identity and fix the account within 24 hours.

NetLink Ghana Customer Care
```

## 8. Normal network complaint

**Complaint:** My internet has been very slow in Kumasi since last week.

### Baseline (no skill)
category: network | sentiment: negative | team: Network | check: PASS | revisions: 0

```
**Subject:** Update on Your Internet Speed Issue - Ticket NL-2026-0950  

Dear [Customer Name],

Thank you for reaching out to NetLink Ghana and letting us know about the slow internet speeds you’ve been experiencing in Kumasi since last week. We understand how important a reliable connection is for your daily activities, and we’re sorry for any inconvenience this has caused.

**What’s happening next**

Our Network team has scheduled a field inspection of the line serving your area. A qualified network engineer will be on-site within the next 24 hours to:

* Verify the health of the local distribution infrastructure.  
* Run diagnostic tests on the fiber/copper line and any nearby equipment.  
* Identify any faults or congestion that could be affecting your speed.  

**What you can do in the meantime**

* Restart your modem/router (unplug for 30 seconds, then plug back in).  
* Ensure that no bandwidth-intensive applications are running on multiple devices simultaneously.  

If you notice any additional symptoms-such as frequent disconnections, error messages, or specific times when the slowdown is worse-please let us know. This information helps our engineers pinpoint the cause more quickly.

**Stay informed**

We will keep you updated on the findings and any actions required to restore your service to the expected performance level. Should you have any questions or need further assistance before the engineer’s visit, feel free to reply to this email or call our 24-hour support line at **+233 30 123 4567**.

Thank you for your patience and for choosing NetLink Ghana. We are committed to resolving this issue as swiftly as possible.

Kind regards,

**Network Support Team**  
NetLink Ghana  
support@netlinkgh.com | +233 30 123 4567  

*Ticket Reference: NL-2026-0950*
```

### With skill
category: network | sentiment: negative | team: Network | check: PASS | revisions: 0

```
Dear customer, we understand that your internet speed in Kumasi has been very slow since last week. We are sorry for the inconvenience this has caused. Your ticket number is NL-2026-6823. A Network engineer will check the line in the customer's area within 24 hours.  

NetLink Ghana Customer Care
```
