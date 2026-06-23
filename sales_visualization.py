import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ১. মূল ডাটা বা সিএসভি ফাইল রিড করা
df = pd.read_csv('saif_electronics_sales.csv')

# ২. ডাটা প্রসেসিং (Total_Amount কলাম তৈরি করা)
df['Total_Amount'] = df['Quantity'] * df['Price']

# ৩. দেশের ভিত্তিতে ডাটা গ্রুপবাই করে বড় থেকে ছোট আকারে সাজানো
country_sales = df.groupby('Country')['Total_Amount'].sum()
sorted_country_sales = country_sales.sort_values(ascending=False)


# ========================================================
# এখান থেকে ভিজ্যুয়ালাইজেশন ও ইমেজ সেভ করার পার্ট শুরু
# ========================================================

# ৪. বার চার্ট তৈরি এবং ইমেজ হিসেবে সেভ করা (Bar Chart)
print("==== ১. বার চার্ট (Bar Chart) তৈরি ও সেভ হচ্ছে... ====")
plt.figure(figsize=(10, 6))

# Seaborn দিয়ে একটি সুন্দর বার-চার্ট আঁকা
sns.barplot(x=sorted_country_sales.index, y=sorted_country_sales.values, palette="Blues_d")

plt.title('Country-wise Total Sales Report', fontsize=16, fontweight='bold')
plt.xlabel('Country', fontsize=12)
plt.ylabel('Total Sales (USD)', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# শো করার আগেই ইমেজ ফাইল হিসেবে ফোল্ডারে সেভ করা
plt.savefig('country_sales_bar_chart.png', dpi=300, bbox_inches='tight')
plt.show()  # চার্টটি স্ক্রিনে দেখাবে


# ৫. পাই চার্ট তৈরি এবং ইমেজ হিসেবে সেভ করা (Pie Chart)
print("\n==== ২. পাই চার্ট (Pie Chart) তৈরি ও সেভ হচ্ছে... ====")
plt.figure(figsize=(8, 8))

# পাই চার্ট আঁকা (autopct দিয়ে পার্সেন্টেজ শো করা)
plt.pie(sorted_country_sales.values, labels=sorted_country_sales.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette("Pastel1"))

plt.title('Market Share by Country (Sales Percentage)', fontsize=16, fontweight='bold')

# শো করার আগেই ইমেজ ফাইল হিসেবে ফোল্ডারে সেভ করা
plt.savefig('market_share_pie_chart.png', dpi=300, bbox_inches='tight')
plt.show()  # চার্টটি স্ক্রিনে দেখাবে


# ৬. লাইন চার্ট তৈরি এবং ইমেজ হিসেবে সেভ করা (Line Chart - Sales Trend)
print("\n==== ৩. লাইন চার্ট (Line Chart) তৈরি ও সেভ হচ্ছে... ====")
plt.figure(figsize=(10, 5))

# প্র্যাকটিস করার জন্য বিগত কয়েক মাসের একটি ডামি ডাটা
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales_trend = [1200, 1500, 1300, 1800, 2100, 1950]

# লাইন চার্ট প্লট করা (linewidth=2 দিয়ে স্ট্যান্ডার্ড মোটা এবং linestyle='-' দিয়ে টানা সোজা রেখা)
plt.plot(months, sales_trend, marker='o', color='b', linewidth=2, linestyle='-')

plt.title('Monthly Sales Trend (Jan - Jun)', fontsize=16, fontweight='bold')
plt.xlabel('Months', fontsize=12)
plt.ylabel('Sales in USD', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)  # ডট ডট এবং হালকা ব্যাকগ্রাউন্ড গ্রিড

# শো করার আগেই ইমেজ ফাইল হিসেবে ফোল্ডারে সেভ করা
plt.savefig('monthly_sales_trend.png', dpi=300, bbox_inches='tight')
plt.show()  # চার্টটি স্ক্রিনে দেখাবে

print("\n--- আলহামদুলিল্লাহ, ৩টি চার্টই সফলভাবে তৈরি এবং ইমেজ হিসেবে সেভ হয়েছে! ---")