# Chatbot Pricing Configuration Guide

## Overview
The chatbot now uses **dynamic pricing** that you can easily update through the Django admin panel without touching any code!

## How to Update Prices

### Step 1: Access Django Admin
1. Go to your admin panel: `http://your-site.com/admin/`
2. Login with your admin credentials

### Step 2: Find Chatbot Settings
1. Look for **"Chatbot Settings"** in the left sidebar
2. Click on it to view/edit settings

### Step 3: Update Information
You can now edit:

#### Pricing (Starting Prices)
- **Sublimation Price**: Default ₱150
- **Tarpaulin Price**: Default ₱500
- **Lanyard Price**: Default ₱50
- **Mug Price**: Default ₱200

#### Contact Information
- **Contact Phone**: Default (123) 456-7890
- **Contact Email**: Optional email address

#### Delivery Times
- **Metro Manila Delivery**: Default "1-2 days"
- **Provincial Delivery**: Default "3-5 days"

#### Turnaround Times
- **Standard Turnaround**: Default "3-5 business days"
- **Rush Turnaround**: Default "1-2 business days (additional fee applies)"

### Step 4: Save Changes
1. Click the **"Save"** button at the bottom
2. Changes take effect immediately!

## Where These Prices Appear

The chatbot will automatically use your updated prices when customers ask about:
- General pricing inquiries
- Specific product questions (sublimation, tarpaulin, lanyards, mugs)
- Delivery timeframes
- Turnaround times
- Contact information

## Example Customer Interactions

**Customer asks:** "How much for sublimation?"
**Chatbot responds:** "Prices start at ₱[YOUR_PRICE]..."

**Customer asks:** "What's your contact number?"
**Chatbot responds:** "Call us at [YOUR_PHONE]..."

## Notes
- Only ONE settings record exists (you can't create multiple)
- You cannot delete the settings (only edit)
- All changes are logged with timestamps
- Prices support decimals (e.g., ₱150.50)

## Admin Price Quote Feature
The admin chat interface also has a "Set Price Quote" button that:
1. Auto-generates a formatted quote message
2. Allows you to **edit the message** before sending
3. You can customize pricing, quantities, and message text
4. Perfect for giving custom quotes to specific customers

---

**Last Updated:** Auto-updates when you save changes in admin panel
