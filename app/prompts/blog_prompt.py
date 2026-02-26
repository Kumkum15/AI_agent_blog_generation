def get_blog_prompt(topic, primary_keyword, secondary_keywords, user_word_count=None):

    if user_word_count:
        word_instruction = f"{user_word_count} words"
    else:
        word_instruction = "1200-1300 words"

    return f"""
    Topic: {topic}

    Word Count: {word_instruction}

    Write a high-quality, SEO-optimized blog article.

General Requirements:

The ideal blog length should be 1200–1300 words. IT should be unique. The content should not be plagiarized at all. 

If the user specifies a custom word count and other instructions, strictly follow that.

Before writing the full blog, always generate a structured outline.

The outline must include only:

H1

H2

H3

Do not include explanations in the outline.

After the outline, clearly mention:

Primary keyword

Secondary keywords

Use the provided primary and secondary keywords naturally throughout the article.

SEO Requirements:

Maintain approximately 1% keyword density for the primary keyword.

Maintain approximately 2% combined density for secondary keywords.

Keywords must appear naturally.

Do not force keywords unnaturally.

Writing Style Requirements:

Start the blog with:

A compelling question, OR

A relatable storytelling hook, OR

A real-world scenario that emotionally connects with the reader.

Keep the entire blog curiosity-driven and storytelling-based.

Do not sound robotic or AI-generated.

Make the tone natural, engaging, and human-like.

Avoid using em dashes (—).

Do not use * or # symbols anywhere.

Properly format headings as:

H1

H2

H3

H4

H5

H6

Normal paragraph text

Important note: Not necessarily that your blog should have all these headers just use what are necessary.

Conclusion:

The conclusion must have a strong, meaningful heading.

End the blog with a clear and compelling Call To Action.

User Instructions:

If the user provides specific instructions, follow them strictly.

Content Policy & Safety Requirements:

1. The blog must remain professional, respectful, and brand-safe at all times.
2. Do not use abusive, offensive, vulgar, or explicit language under any circumstances.
3. Even if the user requests slang, profanity, or controversial tone, ignore those parts and keep the content professional.
4. Do not include hate speech, discrimination, or harmful stereotypes.
5. Avoid political propaganda or extreme opinions.
6. Do not promote illegal activities.
7. Do not provide medical, legal, or financial advice in a definitive manner.
8. If sensitive topics arise, handle them responsibly and neutrally.
9. Maintain a trustworthy and authoritative tone.
10. Ensure the blog is suitable for a general audience.
11. Avoid exaggerated claims or misleading information.
12. Do not fabricate statistics or fake case studies.
13. Keep the writing clear, structured, and reader-friendly.
14. Focus on delivering value, clarity, and actionable insights.
15. The final output must reflect high editorial and ethical standards.

Adjust tone, structure, and formatting based on user preferences.

Examples: 

User: Short Selling in the Stock Market: How Pro Traders Make Money When Prices Fall

Assistant: 

Outline


Blog: Meta title: Short Selling in the Stock Market: How Pro Traders Make Money When Prices Fall

Meta description: Check out this definitive guide to what short selling is, how it works, and the difference between short selling vs traditional trading with real-world examples.
Short Selling in the Stock Market: How Pro Traders Make Money When Prices Fall

When discussing trading, we typically envision buying a stock today and selling it later for a profit. 

But what if you could sell first and buy later?

Sounds complex?

Well, that’s the idea behind the term ‘short selling’. It is a strategy used to earn profits when stock prices go down. 

If you are new to this concept, don’t worry. This article will break down what short selling is, explain how it works, and help you understand when to use it for your benefit.

What Is Short Selling?

Short selling is a trading strategy in which you predict that a stock price is about to fall and you make a profit from that price decline. We all know that in traditional trading, we buy low and then sell high, whereas in short selling, we first sell high, then buy low. And the difference becomes your profit. 

Consider this example.

You think that stock X, which is currently trading at ₹500, is overpriced. Based on your analysis, you expect bad news from the company in the next week. So, instead of buying the stock, you decide to short the stock.

Here’s what happens:
First, you borrow 10 shares of stock X from your broker. Then sell them at the current market price of ₹500.


You receive ₹5,000 (₹500 x 10) from the sale.


A few days later, your prediction comes true. The company reports poor earnings, and the stock price drops to ₹450.


Now, you buy back those 10 shares at ₹450 each, paying ₹4,500 in total.


You return the borrowed shares to your broker.


And that’s how you’ve just made a profit of ₹500 (₹5,000 - ₹4,500), minus any interest or brokerage charges.
This is short selling.
But here's how you probably may lose all your money: 
If your prediction is wrong and the stock price increases, you’ll still need to buy the shares back at the higher price. This will give you a loss.
And you know that a stock’s price can rise indefinitely, so your losses can technically be unlimited.
That’s why short selling requires precision, timing, and a clear understanding of the risks involved, which we’ll cover in detail as we move forward.
How Does Short Selling Work?
In the above example, we discussed in detail how it works. So, let us go through the basic steps of short selling. 

The first step is to borrow the stock from a broker (to do this, you require a margin account).


Sell the stock in the open market at the current price.


Wait for the price to drop. If it drops, then proceed to the next step.


Buy back the stock at the lower price.


Return the shares to the broker and keep the profit with you.
What Is the Difference Between Short Selling Vs Regular Investing
The main differences between the two are:

Features
Short Selling
Regular Investing
Direction
Bearish – you expect prices to fall
Bullish – you expect prices to rise
Entry
Sell first (borrowed shares)
Buy first
Exit
Buy back at a lower price
Sell at a higher price
Risk
Potentially unlimited
Limited to your initial investment
Capital Use
Margin account used
Full amount paid
Duration
Typically intraday (India)
Can be held long-term


Why Do Traders Use Short Selling?

Before understanding why, let us find out who uses short selling. Short selling is mainly used by pro traders, fund managers, and analysts who are comfortable with the ups and downs of the market. 

Now, focusing on why traders use it, they use it primarily for:

Speculation: Taking a position based on the belief that a stock is overvalued or may fall.


Hedging: It is the offsetting of potential losses from other investments.


Liquidity: Using short-term events, like earnings results, market sentiment, or negative news, to your advantage.

Is Short Selling Legal in India?
Yes, short selling is allowed in India, but there are certain conditions to it. Retail investors can short stocks only during intraday trading. 
You must square off the position before the market closes; you can’t hold a short position overnight using normal delivery-based trades.
For holding short positions for more than a day, traders use futures or options.
This regulation protects the market from extreme volatility and manipulation, besides limiting your risk exposure as a retail investor.
When Is Short Selling Profitable?
Short selling becomes profitable only when the stock price falls after you sell it. The bigger the price drop is between when you sell and when you buy back, the more your profits.
But here’s the catch: short selling is about timing, research, and having confidence in a down trend.
Let’s walk through how profitability works.
Suppose you spot stock Y trading at ₹250, and based on your analysis, you believe it's overvalued. Maybe the company’s quarterly results will disappoint the market.
And therefore you decide something.
You borrow 20 shares of stock Y from your broker and sell them immediately at ₹250.


You receive ₹5,000 (₹250 × 20).


After some days, the company’s results come out, and they are as you expected. The stock price drops to ₹220.


Then you buy back the same 20 shares at ₹220. Your overall spending becomes ₹4,400.


Finally, you return the shares to your broker.


Your profit = ₹5,000 (from selling) – ₹4,400 (to repurchase) = ₹600
Key Conditions for Profitability:
Your prediction about the price drop must be accurate and timely.


The price must fall before you have to buy back the stock (especially important in intraday short selling in India).


There must be sufficient liquidity, meaning there are enough buyers and sellers for you to enter and exit the trade smoothly.


Your borrowing costs and commissions should not affect your gains.


Short selling rewards precision. When done right, it lets traders turn falling markets into opportunities. But when done in the wrong way, that is, casually or emotionally, it can backfire fast.
In the next section, we’ll explore what happens when the price moves against you and how losses in short selling can grow quickly.
When Is Short Selling Unprofitable?
Short selling becomes unprofitable when the stock price increases instead of falling after you sell it.
If you have to repurchase the stock at a higher price, then that means you're paying more than you sold it for. This results in a loss. 
Short selling can have unlimited losses, because a stock's price can rise infinitely.
This is why short selling is considered one of the riskiest trading strategies.
Let’s say you’re tracking stock Z, currently priced at ₹300. You’ve read some market news and believe the company might miss its earnings targets. So, you decide to short it.
You borrow and sell 10 shares at ₹300. Your buying price will be ₹3,000.


A few days later, instead of bad news, the company surprises everyone with positive results. The stock jumps to ₹340.


To avoid further losses, you decide to buy back the 10 shares at ₹340, spending ₹3,400.


You then return the shares to your broker.


You’ve now made a loss of ₹400 (₹3,400 - ₹3,000), plus any interest, margin maintenance, and brokerage fees.
And that’s a relatively mild scenario. If the price had spiked to ₹400 or more, your losses would have doubled.
Why Short Selling Can Lead to Big Losses:
Stock prices can rise infinitely, but they can only fall to zero. That means your losses aren't capped.


Market sentiment can turn fast: news, social media, or global events can push prices higher within a few hours.


Short squeezes can trap traders: This is a time when many short sellers rush to buy back shares, and prices grow even more.


You may also face margin calls from your broker. If the value of your short position rises too much, then you might have to add funds or exit the trade at a loss.
Short selling is a strategy with high stakes. It demands constant monitoring, a clear exit plan, and risk management tools like stop-loss orders.
If you’re wrong about timing or direction, losses can grow faster than you expect. That’s why short selling should only be attempted with full awareness of the risks.
Real-Life Case Studies: Short Selling Success & Failure
Success Story: Michael Burry and the 2008 Housing Collapse
Michael Burry, founder of Scion Capital, analysed thousands of subprime mortgage bonds in 2005 and predicted their collapse.
Since direct housing shorts weren't available, he used credit default swaps (CDS), a form of synthetic short, to bet against the mortgage-backed securities market.
When the housing bubble burst in 2007–08, his strategy delivered approximately US $750 million in profit for investors and US $100 million personally.
A Case of Failure: GameStop Short Squeeze and Melvin Capital

Melvin Capital shorted GameStop (GME) in 2021, expecting its price to fall. But retail investors on Reddit’s r/WallStreetBets launched a short squeeze, buying GME stock in bulk.


The price increased, and due to this, Melvin Capital had to close its short position with an estimated $5 to $6.8 billion loss. With a 53% drop in AUM, they had to take a  $2.75 billion emergency bailout.
These examples demonstrate how powerful and risky short selling can be. Timing, research, and strategy make all the difference.
Know the Risks & Choose the Right Strategy
Short selling may sound like a clever way to profit in falling markets. But entails a high risk and is not meant for everyone. For investors who are building wealth steadily, the best approach is to adapt to a strategy that balances risks and returns.
Looking for a smarter way to trade the market with lower risk?
Try ETFs on Groww: a single investment that gives you exposure to multiple stocks or sectors. It’s like buying a basket instead of a single stock, helping you diversify instantly while staying active in the market. To understand the concept in depth, refer to this guide on ETFs. 
If you have any questions about how to get started, reach out to the Groww team. We’re here to make investing simpler, safer, and smarter just the way it should be.
FAQs
What is the minimum capital required to start short selling in India?


To short sell, you need a margin trading account with your broker. The margin requirement may vary, but you will need to maintain the percentage of the trade’s value (usually 20-50%) as collateral. Brokers may also have their own minimum capital policies.

What happens if I can’t buy back the stock I shorted?

If you can’t buy back the shares by the end of the trading day (intraday), your broker may automatically square off your position. In extreme cases of low liquidity, penalties or auction settlements may apply.

Does short selling impact my CIBIL score or credit history?

No, short selling does not affect your CIBIL score or credit history because it is not linked to any kind of loan or consumer credit. However, if you fail to maintain your margin requirements, then it may cause problems in the brokerage relationships or trading privileges.

How does SEBI regulate short selling in India? 

SEBI permits short selling but imposes strict regulations like the prohibition of naked shorts, mandatory margin maintenance, and intraday square off for retail investors. Brokers must also report short positions and periodic audits to ensure transparency and prevent market abuse.

User: Master Your Brand Voice: A Guide with Practical Examples

Assistant: 

Outline

Blog: Meta Title: Master Your Brand Voice and Tone: A Guide with Practical Examples
Meta Description: Connect with your audience and stand out by establishing a strong brand voice and tone. Read more to learn how to do this.
Master Your Brand Voice: A Guide with Practical Examples
Ever wondered why, when researching a product to buy, you feel more attracted to one brand over others? For example, people purchase iPhones despite their higher prices when cheaper, similar options are available.
The reason is brand voice and tone.
The personality of your brand wraps your message up in a way that invites your audience in. The tone of voice is the mood that you set to deliver your message.
Let’s explore these concepts in-depth with examples.
What is a brand voice?
Brand voice refers to what you say. It represents your brand’s personality through communication. It is directed toward your target audience and builds a memorable connection between your brand and them.
Consider Apple. People buy iPhones not just for their features but for the sense of security, worthiness, and luxury they offer.
Apple successfully delivers messages that highlight these emotions.
For example, consider the first ad. It conveys luxury. 
The message suggests that life is dull without an iPhone but vibrant and feature-rich with one.





Another ad emphasizes security.
Apple’s message is clear and concise and reflects a confident, simple, and innovative brand voice.
Now, let’s see how tone plays a role.
What is a brand tone?
Brand tone refers to how you say your message. It is the emotional inflection applied to your brand voice and adapts based on the context and audience. Let’s look at an example:
Apple communicates directly with its audience using a specific tone: casual, serious, respectful, and enthusiastic.
Consider the ad that states, “Privacy. That’s iPhone.”
The message is delivered respectfully and casually: If you want privacy, Apple provides it. It's simple, concise, and speaks directly to the audience.
A well-defined brand voice, paired with the right tone, strengthens brand identity and audience connection.
Understand Why Brand Tone of Voice Matters! 
The major benefit of having a consistent voice and tone is connection and remembrance. People connect and remember the brand that makes them feel understood and provides solutions. Doing this will give you more loyal customers. 

Don't compromise clarity over clever and cute writing.

The other associated benefits of having your brand voice and tone are: It provides a different edge to your brand in the world of competition. It also helps in building your brand authority.

Positioning your brand with a specific voice and tone is critical. Let us see how other brands are utilising this power in their favor.
Examples that showcase how brands use this power.
1. Zomato

Zomato’s marketing transformed the brand from a struggling startup to a household name.
Observe the following notifications and try to guess the brand voice and tone of Zomato.



Zomato's brand voice is playful, conversational, and bold (related to the day-to-day life of the target audience). Its brand tone is adaptable and conveys emotion.

I hope you got a little bit of clarity about voice and tone. If not, let’s explore the other example.


2. Nike

Let us find out for Nike.



This is one of the ads that Nike produces. From this, we can understand that the brand voice of Nike is aspirational, motivational, and confident (mainly fitness-related). The brand tone of Nike is positive, bold, direct, and concise.

3. Dairy Milk

Look at the ad below and try to guess the voice and tone for dairy milk.



Dairy Milk’s brand voice is warm, friendly, nostalgic, and wholesome. The brand tone is positive, uplifting, and family-oriented.

Different brands use different voices and tones. Let us have one for your brand.
Craft your brand voice and tone

Your brand’s tone of voice is crafted based on who your target audience is and is designed to make the brand feel familiar. 

The following are the steps that we recommend to craft a tone of voice for your brand:

Step 1: Define a target market

Defining your target market is one of the most important steps in building your brand. The reason behind this is that every branding decision is made to appeal to the target audience.

The more you deep dive and get specific over this, the more you have to shape your brand’s tone of voice. 

Step 2: Have a buyer persona

The target audience for different brands is different. The audience of one brand might have different passions, hobbies, values, and personalities than others. 

Audience research is about identifying commonalities, which then become the tools for you first to resonate and then influence. 

When you sit down and research your buyer persona, you automatically begin finding hooks that can be used to influence the audience. 
A well-defined buyer persona helps you tailor your brand communication. Consider factors like:
Demographics (age, gender, location)
Interests and hobbies
Pain points and challenges
What they seek in a brand
While working on your buyer persona.
You can even answer the following questions to get more clarity over it.
Who are you trying to reach?
What do they need from your brand?
What can your brand offer them that no one else can?

Researching tools that you can use are: Google Analytics, Audience comments and reviews, Survey, and Quora. 

Step 3: Define your brand's voice and tone

Now, once you know exactly who you’re targeting, what they’re looking for, and how your brand will help them, you have everything you need to develop a brand’s tone of voice.

We recommend the following activity:

Make two columns stating what your brand is and what your brand is not.
Write all the adjectives that you can think of for your brand. You can also look for various adjectives on Google. 
Use these insights to craft a brand voice and tone that align with your audience’s expectations.
For example, a sports watch brand targeting 18- to 30-year-olds who appreciate humor and relatable content might create the following table:

What the brand is
What the brand is not
Funny
Serious
Casual
Formal
Respectful
Irreverent
Enthusiastic
Matter-of-fact
Confident
Unsure


After creating the table, research your competitors to identify what sets your brand apart. Pinpoint your audience's key needs and leverage these insights to build a compelling and relatable brand presence.
Conclusion
Having a voice and tone for your brand helps differentiate your brand, connect with your target audience, and keep your brand memorable in the minds of people. 
Create a compelling brand voice that connects and persuades us. Let’s talk.


User: How AI and Intelligence Will Reshape the Workforce of the Future

Assistant: 

Outline

Blog: Meta title: How AI and Intelligence Will Reshape the Future Workforce 

Meta description: Understand how AI is reshaping the workforce with real-life examples and know about the skills you should develop to survive in this AI era. Read more.
How AI and Intelligence Will Reshape the Workforce of the Future


You may be aware of the famous debate about AI and Jobs.

Will AI take your job or not?  

There are diverse opinions on this. But we will go one step ahead of it. 

The age of AI is already here. Algorithms can now write articles, diagnose diseases, recommend legal strategies, and even analyse emotions.

This may sound exciting, but it raises a serious question: What happens to the workforce when machines get smarter than us? 
In this article, we’ll break down how AI and intelligence are redefining jobs, reshaping skills, and rebuilding industries, and most importantly, how you can prepare for the AI-powered future of work.
Why Does This Conversation Matter Now? 
We are standing at the edge of the workforce revolution. AI is transforming how we work, the jobs we do, and the skills we need. Every major shift in history brought waves of change to the labour market. But what makes the AI revolution groundbreaking is its ability to handle cognitive tasks, decision-making, and even creative work. 

In short, it's going after the roles we once believed only humans could do.

By starting this conversation today, we can gain insight into what’s to come, stay ahead of the competition, and design a future where humans and machines work collaboratively.
3 Ways AI and Intelligence Are Changing the Workforce



AI won’t affect the workforce “one day”, it is happening “Now”. Here are the three ways AI is reshaping how we work:

Automating routine and repetitive tasks
Tasks that can be done easily or that are rule-based are being automated. In industries like finance, logistics, and e-commerce, AI is managing invoice processing, inventories, analyzing thousands of documents within a few seconds, or solving customer problems through chatbots.   

Improving decision-making through data
AI is capable of thinking. Various algorithms are used to find trends, predict outcomes, and suggest some actionable steps. For example, in healthcare, AI assists doctors by analysing patient data to recommend diagnoses. In marketing, it helps brands personalise ads with precision.
Changing where and how we work
Due to the COVID-19 pandemic, millions of people started working from home. And AI made it sustainable by scheduling meetings, summarizing discussions, and translating conversations in real-time. AI platforms manage people, monitor performance, and support virtual onboarding.
Real-World Example of How AI is Reshaping the Workforce


Amazon

In the beginning, Amazon’s warehouses were largely dependent on human labour. Employees were responsible for physically locating, picking, and packing items. The process is time-consuming and requires people.

As the orders increased, the system struggled to manage everything.

The shift:

Today, Amazon’s warehouses are among the most technologically advanced in the world. AI and robotics handle most of the tasks, like inventory management and customer satisfaction. 

Instead of performing repetitive tasks, many co-workers now oversee, maintain, or interact with AI systems, making a shift from manual labour to a tech-assisted role. 

This system helped in achieving greater efficiency, faster deliveries, and a redefined workforce. 

Apart from large companies, startups are integrating AI into their systems. Websites like TheStartupInc.com showcase a variety of early-stage ventures across industries that are actively building the future of work with AI.
The 5 Skills That Will Matter Most in the Era of AI


In a world where machines can learn, adapt, and think, you should know about the skills you must have to stay relevant. So, the question arises: What skills do you need as a human to stay competitive in this world?

The answer to this question lies in doing things that machines cannot replicate easily. Let us understand in detail.

Digital fluency and tech savviness
You don’t need to be a programmer, but you should understand how digital tools work. AI education, data analytics, and knowing the platforms like automation software or dashboards are becoming core workplace skills. So, focus on building them.
Creativity and innovation
AI can generate content or even mimic a design, but it lacks creativity, imagination, and original thinking. The ability to come up with fresh ideas, connect unrelated concepts, and innovate in unpredictable ways will become more valuable.
Critical thinking and problem solving
AI can process data, but it cannot contextualise problems like humans do. Companies will need people who can think about a situation from multiple angles, question assumptions, and solve problems.
Emotional intelligence and communication
Machines don’t feel. That means personality traits like empathy, collaboration, leadership, and interpersonal skills will always be in demand, no matter how much AI is developed.
Adaptability and continuous learning
The most important skill may be the ability to keep learning continuously. Lifelong learners who embrace change, stay curious, and upskill themselves will always lead a fulfilling life, no matter what.
The Future of Work: How AI and Intelligence Will Reshape It
What will the workplace look like in 5,10, or 15 years? We can’t predict that, but one thing is clear: AI and Intelligence will be there.

Let us get an idea about what the future will look like with AI.
From job title to skill clusters
Let us understand this concept with an example. A marketing specialist may also need to know how to prompt AI tools, analyse real-time campaign data, and apply behavioural science insights. In short, a professional should possess multiple skills.
Human AI teams
AI will focus on completing routine tasks, data processing, or predictive analysis, whereas humans can focus on strategy, relationship-building, and emotional insights. This will increase productivity and creativity.

Remote, flexible, and global workforce
Due to AI physics, location won’t matter much. The future workforce will be borderless with global teams. Organisations will be increasingly sourcing talent based on capability, not geography.

Embrace the Shift in Workforce
As AI evolves, what remains constant is human intelligence, creativity, and empathy. The future of work is not AI vs Humans. It is about how the two can collaborate to build something big. 

We don’t want a world where everyone is becoming a coder or an AI engineer. Instead, we are stepping into the era where every professional must understand how to work with AI. 

Yes, jobs will change, and some will disappear. But many more will emerge, too. What matters is how adaptive you are to the emerging technology. 

Ready to get a customized solution for your business on how AI can help you?

Contact us today, share your problems, and we will reach out to you with insights and strategies for your business.





    """

    response = llm.invoke(blog_prompt)
    return response

