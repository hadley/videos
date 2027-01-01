# on data, stats, & philosophy

**Jason Calacanis:** People have told me you're the preeminent data science person in the world. I don't know what exactly, if that is—you're laughing—but I think it's true because you wrote RStudio, which is the open source software that everybody uses to do big data statistics. Is that fair?

**Hadley:** Yeah, I didn't write RStudio itself, but I've written a lot of R packages that help people do data science.

## Why data science has grown

**Jason Calacanis:** When you define data science, I gave my little preamble of why I think it's important. I saw you nodding in my peripheral vision. Data science has become super important in the last 10 or 20 years in a way that it wasn't as big of a focus before that. Is that because we're storing more data?

**Hadley:** I think it's part of that. I think it's also because our ability to compute on that data and do stuff with that data has grown substantially. I also think there's this slow process of people understanding that data is really valuable.

There's, I think, a very natural human ability to tell stories about things, to base decisions on anecdotes. And it takes quite a while before people learn that, hey, data is a really great way of—even better than anecdotes—of making decisions.

**Jason Calacanis:** Yeah, we have a lot of anecdotal data in things like presidential races or when people are debating social policy. Looking at the legalization of marijuana, it's been decades and decades of people saying, hey, this thing is incredibly dangerous, and then all of a sudden it flips and it's like, well, actually it turns out it's not that dangerous. And then maybe alcohol is the biggest, most dangerous drug of them all.

![A man in a blue jacket speaks across the table to a man in a red sweater. Both have laptops and microphones.](images/00182.jpg)

## Data-driven decisions in sports

**Jason Calacanis:** What do you think we've learned in society in the last 10 or 20 years, to you, that has been profound that data science has shed a light on? When you're looking at different discoveries and different ways of looking at the world, are there things that you think in 10 years even or 20 years people will look back and say, my God, didn't these people look at the data? And that the data made it super clear that this was a better option?

**Hadley:** To me it's not necessarily about the big things but lots and lots of the little things. One thing to me, like, how do you pick who should you recruit for your sports team? I think that's a great example because there's been this huge transition from going based on, like, how do they look, what's your gut instinct, to looking at the data and consciously and rationally making decisions based on data rather than the stories you tell yourself or anecdotes.

**Jason Calacanis:** The Moneyball movie was based largely on looking at statistical anomalies, people who were great all-around players but maybe they didn't have the big names or they didn't swing for the fences, as it were, but they were really good utility players, I guess. They got the job done.

**Hadley:** I think the other thing that's interesting, and I'm no expert in sports, but baseball, it's very easy to tell who's contributing the runs. Like basketball, it's much harder. I think what's interesting is people are coming up with methods to say, like, how can we measure, like, this guy doesn't make a lot of shots but when he's on the field, everyone else does better.

**Jason Calacanis:** What do they call that? Plus-minus? When you're on the court, the team is up this many points versus when you're not on the court, they go down this many points because some people are doing tip-ins or they're setting great screens, things that don't come up in the typical shooting percentage or rebounds. Very minor statistics.

## Collecting the right data, not just more data

**Jason Calacanis:** Is the issue that we're getting super good at the collection of data? Because it seems to me a lot of this sensor data in the world is having a profound impact. There are many startups now that are looking at soil and moisture in soil and nitrogen in soil to understand how to fertilize an acre more efficiently, etc.

But we have so much more data on traffic patterns, on the temperature, all these sensors out there. And it really starts with the smartphone. Are those contributing to this big data revolution?

**Hadley:** They're definitely contributing to the big data revolution. I'm always a little skeptical because it's not about getting more data necessarily, it's about getting the right data. Often, you've got two options. You can try and go out there and collect absolutely everything, which is very easy to do.

**Jason Calacanis:** Sure, you might as well go and do that.

**Hadley:** Or you can be a little bit more thoughtful and think about, what's the smallest amount of work I can do in order to collect the data that's going to be useful? And I think a little bit of that has been lost recently, that people are so excited, like, we can collect absolutely everything, but then you're still overwhelmed. You can't see the forest for the trees.

There's so much data. And to get down to what you need to answer the question you're interested in, that's quite a big challenge.

**Jason Calacanis:** Because the amount of time it takes to process the data, to store the data becomes ridiculous?

![The man in the blue jacket gestures while the man in the red sweater listens from across the room.](images/00485.jpg)

**Hadley:** Mm-hmm, and then so much of it's irrelevant. Ideally you want data that has been collected at random so you know that there's no external process that's influencing which data points are getting selected. If you end up taking all of the data, and this is what statisticians will call a convenient sample, you collect everything that's easy to collect.

**Jason Calacanis:** A convenience sample.

**Hadley:** A convenience sample.

**Jason Calacanis:** Hopefully representative, but—

**Hadley:** Hopefully, but the identifying characteristic is what is convenient to capture, not that it was doing a really good job of representing everything.

I'm always a little bit cautious about collecting more data. That's great, but you do need to make sure you're collecting the right data.

## The moneyballing of journalism

**Jason Calacanis:** How much of an impact has Nate Silver had? I guess in the last presidential election he nailed it using statistics. At least that's the story as I know it. Now they've built this FiveThirtyEight and ESPN property based on data. The New York Times was revolutionized by this data approach.

One person, or him and a couple of people doing data science, were able to make more compelling original content than the other journalists telling anecdotal stories. This has had a huge impact on journalism, hasn't it?

![The man in the blue jacket speaks and gestures with both hands behind his laptop and microphone.](images/00565.jpg)

**Hadley:** I think of this as the moneyballing of a discipline. It only takes a few people using data who are doing much more successfully than people not using data, and everyone realizes, hey, we should be thinking about how to use data and how to use it more effectively. I think that that's happened in journalism. It's happening with sports.

## RStudio, ggplot2 and the growth of R

**Jason Calacanis:** He is a professor of statistics at Rice University, chief scientist at RStudio, which is an open source software platform. You've become a bit of a rock star in this area of big data and statistics. What were the packages that you added to RStudio or R that made you so famous or infamous in this sort of space? In the nerd space.

**Hadley:** In the nerd space. The package I'm most well known for is ggplot2, which is a package for turning data into visualizations.

**Jason Calacanis:** Got it. You have some visualizations right here. Let's take a look at some of these visualizations. RStudio is an open source project, but you also have a for-profit company.

**Hadley:** Yes, that's correct.

![White lines trace commuting connections across Britain against a black background. Dense clusters mark major centers, with the brightest in southeast England.](images/00792.jpg)

**Jason Calacanis:** That's called RStudio as well. Like WordPress has wordpress.com and wordpress.org, there's a group of developers who are contributing to an open source project and you have the hosted version of it. Would that be correct?

**Hadley:** We have open source and commercial versions of all of our products. The commercial versions provide things that big companies care about, like vendor authentication and logging and monitoring and all that kind of stuff. We also provide tools that help teams of R programmers work together.

One thing I think that's really interesting that's starting to happen is now, in a company, you might have 10 or 15 people who all understand R or are working on it. They need tools to collaborate. They also need tools to share their results with the people in their company who are not so familiar with R. We also have a product around that.

**Jason Calacanis:** What type of companies work with your company? Three-letter acronyms from the government?

**Hadley:** Interestingly, there's at least two New Zealand government agencies that work with us. I'm not—

**Jason Calacanis:** They got Kim Dotcom. They busted him. Mission accomplished. You got the biggest terrorist in New Zealand. I kid, Kim, I'm kidding.

**Hadley:** In the US, I think we've talked to the Census Bureau and Bureau of Labor Statistics. All of the big internet companies—Google and Facebook and everyone—is using R these days. R is really big in pharma as well. Sanofi-Aventis and Pfizer and all the big pharmaceutical companies are using R.

The thing that really amazes me is the diversity of people I talk to, not just customers but people using the open source products.

**Jason Calacanis:** When did the open source project start? When did it release its first version?

**Hadley:** I think it was around—I'm going to cheat here and I'll look it up on Wikipedia because I—

**Jason Calacanis:** Yeah, because I've heard about it for a little while.

It's been around longer than you.

**Hadley:** It's been around since 1993, so 23 years ago.

**Jason Calacanis:** Wow, as an open source project?

**Hadley:** It's an open source project.

**Jason Calacanis:** Wow, so it was around pre-web.

**Hadley:** Yeah, it's—

**Jason Calacanis:** That's mind-blowing.

**Hadley:** It's incredible. But it's only in the last few years that it's been skyrocketing in popularity. For a long time it was very popular with statisticians. And it's only recently—and it's amazing to me that I now can have this kind of rock star status, that there are enough people who care about this legitimately very nerdy stuff.

**Jason Calacanis:** There were dozens of people probably using this, or low hundreds of people. How many people are using R now? Thousands, tens of thousands?

**Hadley:** Millions, we think. It's hard to know exactly how many people are using it, but it's definitely in the millions.

## Why visualizations matter in data science

**Jason Calacanis:** Hey, show me some of these visualizations that you have here. And why is visualization important? When you think about statistics, shouldn't it just tell you the number, and is that enough? Why are these visualizations so important?

**Hadley:** Visualizations are important because data science is a fundamentally human activity. I think there are two reasons you can't just rely on numbers. First of all, to get the right number you have to be able to ask the right question. Often you have this vague, ill-formed question in your head, and you need to make it precise enough that you can answer it with a number.

![The network reveals both dense local clusters and longer links between them, with a particularly prominent hub around London.](images/00986.jpg)

Visualizations are helpful at raising hypotheses and thinking, oh, maybe I could summarize it this way or maybe I could summarize it that way. The other great thing about visualizations is that they can surprise you, so you can see something that you did not expect. And that is really difficult to program code to do because how do you tell a computer what's normal, what it should expect?

**Jason Calacanis:** Yeah, so what looks different, what looks unique is something that is a uniquely human process. With artificial intelligence I guess we will start to understand what is unique to us. But what's the first visualization we're taking a look at here? It looks like I'm looking at the cosmos.

**Hadley:** James Cheshire is a geographer in England. This is a map of England where he’s been mapping the ways that people drive, the ways that people travel to work. He has a fascinating book. It’s like a coffee table book that’s full of graphics about London and about England. And a very large number of these have been built using R and other open source tools.

**Jason Calacanis:** When we see these kind of swirly charts that you’re starting to see in a lot of the magazines these days, those swirly charts, those are made with R?

**Hadley:** Some of them are. There’s a lot of them.

**Jason Calacanis:** And they’re Photoshopped after?

**Hadley:** Yeah, sometimes, yes. And sometimes, in a lot of magazines, people draw them in Photoshop or Illustrator directly. Those sort of infographic-y things—in some sense what I’m showing you for R graphics is, to me, completely illegitimate, because the graphics that are really cool is like some scientist looking at something. They’re studying fly larvae and they see something really interesting in a graph that to you or me would be completely boring and uninteresting. Those are the graphs that I really get excited about.

But they’re hard to show to other people, so it’s nice to show these things that look really impressive. But to me, what’s exciting is the people who are using this to gain understanding in the tiny little area of science that they’re interested in, or helping understand what’s driving things in their company.

## Turning data into a compelling story

**Jason Calacanis:** Where do you hope the world gets to in terms of how we progress as a society through the use of data? Because let’s face it, this is complicated stuff, interpreting data. And we live in a society where we have these great scientists who clearly show us that the planet is heating up. And yet people still look at the data associated with climate change, which is irrefutable, and still make arguments in the face of data, charts, visualizations, whatever it happens to be, and a unanimous vote by scientists that this is happening, and they still try to deny it.

**Hadley:** I think that’s one of the limitations of data, is that people are not rational. You don’t persuade people generally by showing them the data. You persuade them by telling them a story, by taking the data and turning it into a narrative that they can understand and tie into things that they’ve experienced in their life.

I think data is fantastic, but it’s not the be-all and end-all. You can’t answer every single question with data. You do need to be able to package it up and provide a narrative that people can understand and is compelling to them.

**Jason Calacanis:** How are data scientists working with, say, journalists or other storytellers? Because you’re saying that you can’t have one without the other. You need to have the anecdotal with the data or the storytelling with the data. You have to be able to tell a story through data. Who’s doing that really well? Who do you look at and say, my God, this is such a great alignment of that?

**Hadley:** I think you’ve mentioned them already, FiveThirtyEight and The Upshot. I think they’re fantastic, and now not just journalists, but a lot of journalists are becoming legitimate data scientists, so they understand how to use the data, they understand how to tell a story. I think that’s a really compelling combination.

**Jason Calacanis:** Show me some more of these visualizations you have here. These are the London people traveling. That sounds pretty interesting.

**Hadley:** This is a real workman graph. Let me show you the non-animated version. Often you want to label stuff in your graph. When you label things, if you put them where the data is, you get something like this where you’ve got this massive blob of overplotting.

![Car names crowd together on a plot of mpg against weight, making several labels hard to read. Below, the page describes an algorithm for repelling overlapping labels.](images/01267.jpg)

**Jason Calacanis:** Yeah, everybody’s used to Excel or some spreadsheet where, when you put stuff on a chart, it layers it on top of each other. Completely stupid.

**Hadley:** This is a neat package, not written by me, written by someone else in the R community, called ggrepel. What it does is it makes all the labels repel each other so you can more easily see what’s going on. There’s a cute little animation of that in action down here.

**Jason Calacanis:** Yeah, they’re bouncing off of each other, all the labels.

**Hadley:** Exactly. Sometimes it’s little stuff like this that makes your life as a data scientist so much easier because you can say label list, and the computer figures out for you where to put the labels rather than you having to painstakingly move them around until you can see everything.

## Education and statistical literacy

**Jason Calacanis:** Where should we be focusing our data scientist resources? If you could take 100 data scientists using R and say, hey, get on this project because it’s going to have the biggest impact for society in some way, where would you, as the president of data scientists, tell them, go here first? Is it in the DNA? Is it in our curing cancer moonshot that President Obama is now doing?

**Hadley:** I guess my feeling would be to say, invest it in education. Let’s figure out how can we help people get smarter faster. How can we help people to learn better? Because I think it not only pays off, but the payoffs accumulate and you get this spiraling.

![The guest speaks into a microphone at a table, with a sticker-covered laptop in front of him.](images/01365.jpg)

**Jason Calacanis:** Compounding.

**Hadley:** Exactly. If society got smarter, they would make smarter kids, we’d be able to learn more, so learning how to learn and—

**Jason Calacanis:** What do you think the basic understanding of statistics is in society today when you talk to people?

**Hadley:** It’s incredibly low. People don’t even know what percentages mean. It’s abysmal. Though I think it’s interesting that I don’t know if the amount of knowledge has changed, but the attitude is changing to statistics.

I feel like five years ago, if I was at a party and someone said, “Oh, what are you doing?” I’d say statistics. The two most common responses to that was, “Oh, I took a statistics class in college and I hated it,” or they’ll turn around and walk away.

**Jason Calacanis:** Right.

**Hadley:** But now statistics is cool. People are interested in big data and data science. It’s such a weird feeling, going from being a specialist in something that is the most uncool thing that anyone can do to something that people are now getting really excited about.

## Statistics, machine learning and self-driving cars

**Jason Calacanis:** Self-driving cars seem to me to be one of the ultimate big data mapping projects. Are people using R for that?

You wouldn’t actually know, man.

![Two men sit across from each other at separate tables, each with a laptop and microphone.](images/01444.jpg)

**Hadley:** Yeah, I don’t think so.

**Jason Calacanis:** Is that a statistics question? Is it a big data question, like trying to figure out, with all these cars on the road, where they’re going? Or is it more a sensors and don’t bump into each other kind of problem?

**Hadley:** That, to me, feels like this classic machine learning problem where, in some way, the difference between statistics and machine learning is—

**Jason Calacanis:** What is it?

**Hadley:** I think it’s like, by and large—and this is a gross generalization—machine learners care about making really accurate predictions. They want to take all that information coming into the car, the video cameras and the laser distance interferometers, and they want to turn that into prediction, like, what should the car do next in order to be safe?

**Jason Calacanis:** Right.

**Hadley:** I think statisticians generally, traditionally, have not been driven by that. What they’ve been driven by is, how can we understand what is going on at a very low level? How can we do better science? How can we understand how all of these little things fit together?

That’s traditionally meant statistics is pretty low level, works with smaller datasets, they’re trying to answer, what is the underlying theory here? And machine learners are all about getting as much data as they possibly can and thinking, we don’t really care what the mechanism is, how can we do a really good job of predicting what’s going on next?

**Jason Calacanis:** Yeah, answering the question of the moment as opposed to what’s happening at this very moment as opposed to what happened. One is for future looking versus past looking.

## Writing R for Data Science in the open

**Jason Calacanis:** What is the open writing process? What does that mean?

**Hadley:** The last few books I’ve written, I have written them completely in the open.

I think it’s pretty easy now to go to a publisher and say, I want to license my book with a Creative Commons license. I want all this work I’m doing not just to be available to people who are going to drop $50 on a book but also to be available to anyone on the web.

**Jason Calacanis:** The book *R for Data Science*. I have it pulled up here on the screen. I see you’re doing an O’Reilly book, so what animal did they give you?

**Hadley:** That is the nankeen night heron, which—

**Jason Calacanis:** Correct. I was just testing you.

**Hadley:** With O'Reilly books, you may or may not know this, but you're not allowed to request a specific animal. I very politely asked whether it might be possible to have a New Zealand native animal on the cover, and they accommodated me.

![A browser shows chapters including Visualize, Transform, Model, Import and Tidy. Only the lower portion of the book cover is visible.](images/01593.jpg)

**Jason Calacanis:** Tidy data—the book is all here.

**Hadley:** Yes, you got lucky and you picked a chapter that's pretty complete. If you keep browsing around, you'll find there's some chapters that are—if you click on Discover.

**Jason Calacanis:** You've done nothing.

**Hadley:** Exactly. You can see there's—

**Jason Calacanis:** Yep. Now I can edit this page myself.

**Hadley:** Yep.

**Jason Calacanis:** Sign in with my GitHub.

**Hadley:** Yep.

**Jason Calacanis:** I can edit the book.

**Hadley:** Yes.

**Jason Calacanis:** This is occurring on GitHub?

**Hadley:** Yes, the GitHub book.

**Jason Calacanis:** I didn't know people were doing that.

**Hadley:** I'm doing it at least.

**Jason Calacanis:** Hilarious.

**Hadley:** The cool thing is that when you click on “Edit this page,” it's like a wiki, except it creates a pull request on GitHub so I can review the changes before accepting it. Most people just fix little typos and stuff, which is great because I'm a terrible proofreader and I make typos all over the place. A few people contribute paragraphs of text, or maybe they come up with a great exercise to be included.

But for me, what's really great is that motivation that someone has not only read it, but they've cared enough about it to make a change. That makes it so much easier to continue that long process of getting all of your thoughts out of your head and into a book.

I could not go back to writing books like in the old process where you lock yourself away for two years and then the book comes out and then you get feedback on it, by which point you're like, “Oh, I wish I'd known that a year ago,” because—

**Jason Calacanis:** Especially for a technical journal, technology moves so fast, it's hard to print the pages in time. Although O'Reilly does a really good job, I think, with their ebooks and PDFs.

## Building a sustainable RStudio business

**Jason Calacanis:** How big is the company? Is this a boutique company or is this a venture-backed operation? What is this? Is this angel-backed? Maybe I can get in on this.

**Hadley:** It's semi-venture-backed, so we—

**Jason Calacanis:** Semi-venture. Was it angels or—

**Hadley:** We do have venture funding, but the goal of the company is not to go big or go bust. The goal is to create more of a sustainable business. We're currently, I think, at 25 employees, so we're a decent size.

**Jason Calacanis:** That's a lot of mouths to feed.

**Hadley:** Yeah, we've just become profitable, so—

**Jason Calacanis:** Oh, congratulations. People hosting and using the software, the audit trails are enough? People pay hundreds of dollars a month, thousands of dollars a month to do this?

**Hadley:** Most of our products are around $10,000 a year, so—

**Jason Calacanis:** Okay.

**Hadley:** It's not cheap, but it's also so inexpensive compared to rolling your own.

**Jason Calacanis:** Exactly. Especially if you've got a team of four data scientists, a data scientist is going to be setting you back probably at least 150 a year. You only have to save a small amount of their time to recoup $10,000.

Who's the lead investor in this company? Is it some VC?

![The guest in a red sweater sits behind a microphone and a sticker-covered laptop.](images/01993.jpg)

**Hadley:** Yes, and I always forget. I'm not the money guy. My job, I'm the cost center. I just spend the company's money. But I don't make any money for the company.

**Jason Calacanis:** You forget them? You forget your investors? You're not the CEO? I'll have producer Jackie tell me who your investors are. I'm just curious. Where's the base? Where's the company base?

**Hadley:** Boston.

**Jason Calacanis:** In Boston?

**Hadley:** Mm-hmm.

## Where data scientists learn their skills

**Jason Calacanis:** Of all places, very cool. Where do you get all your data scientists? Who produces the best data scientists? Is that an MIT thing or a Harvard thing or where do all these data scientists come from?

**Hadley:** I don't know. I don't think there's currently a really great academic program that's churning out fantastic data scientists. I think there are a lot of universities that are trying to ramp up and get master's of data science.

**Jason Calacanis:** Is that now an actual degree, data science? When did data science become a degree?

**Hadley:** Yep. In the last year or two, I think.

**Jason Calacanis:** Just in the last year or two?

**Hadley:** Yeah.

Master's programs at universities are like that. They are cash cows. A lot of universities try and get in on these trends as quickly as possible.

**Jason Calacanis:** Is that right?

**Hadley:** Because they cost like 40 or 50k a year often. And because of the weird way that budgets work in universities, often in a typical university department, like 90% of the budget is salaries. And those people all have tenure, so there's nothing you can do to change that amount of money. You've got this small amount of money, and bringing in a few extra hundred thousand dollars a year can fundamentally change what a department can do.

**Jason Calacanis:** Very interesting. When you have that master's program and something new that's desirable, higher ed has got this incredible cost basis. It's hard to know if it's worth it. Like, are people teaching themselves data science largely?

**Hadley:** Yeah, I think if you have a PhD in statistics, it's great preparation. Computer scientists are upskilling to learn about the statistics. There's some great courses on Coursera, like Johns Hopkins has a fantastic Coursera.

**Jason Calacanis:** Mm-hmm.

**Hadley:** And then you can pay for, if you want to become accredited—

**Jason Calacanis:** On Coursera for free. Pay for paper, as we say in the biz.

**Hadley:** Pay for paper. You pay to get your degree. If not, you get a pat on the back.

![The interviewer speaks from the left table while the guest smiles across from him.](images/02129.jpg)

**Jason Calacanis:** Exactly. And you get the knowledge.

## Open source infrastructure and R governance

**Jason Calacanis:** RStudio, or R as the open source project, there's hundreds and hundreds of people contributing to this. How do you build a business on an open source project that has all these people who are not aligned necessarily with your business but are contributing? And who are the main contributors to R these days?

**Hadley:** I think part of making a business on open source—there's a lot of infrastructure stuff that's pretty boring to work on. And if you're doing an open source side project, you want to work on something fun. You don't want to work on this low-level plumbing stuff that, sure, makes everyone's lives much better, but it's right down in the foundations and no one ever looks at it.

![The man in a red sweater speaks into a microphone beside a laptop covered in stickers, including an RStudio logo.](images/02170.jpg)

**Jason Calacanis:** Logging, hosting, all this nonsense.

**Hadley:** Yeah. And even installers is another thing, like writing installers that work on everyone's computer. That's like this nightmarish hellhole.

I think one of the things that I like about our company is that we invest in that infrastructure because we want the R community to succeed. And we can see these areas where individual R developers, who are often interested in the data primarily, not the programming, they're not interested in working on these infrastructure tools. We can come in and work on that and make everyone's lives better.

**Jason Calacanis:** And the people who are the main contributors to the R core codebase, these are who?

**Hadley:** They're academics primarily. I think one thing that's interesting about R as an open source community is the average age of R Core, who are the people who modify R, the language itself. I think the average age must be in the mid-'50s or almost—

**Jason Calacanis:** Yeah? Really? Wow.

**Hadley:** These are people who are passionate about open source.

**Jason Calacanis:** You've got a lot of Gandalfs in there, I guess. Lot of white beards in there.

**Hadley:** Yes.

**Jason Calacanis:** These are unique individuals in data science, correct?

**Hadley:** Yes.

**Jason Calacanis:** When they disagree, what happens? Do people cast spells or roll a 30-sided die? What happens in the case that people disagree?

**Hadley:** I think often they stop talking to each other.

**Jason Calacanis:** It's funny, but how does a resolution occur when you've got multiple parties in an open source? This is one of the things that I think people don't understand about governance. There is a governance process, isn't there?

**Hadley:** Yeah. R is different to many other open source programming languages because there isn't that benevolent dictator for life that many languages have. Instead, there's this larger group of people that functions more like an anarchy.

I think what has happened in the R community primarily is people have avoided conflict by sticking to, like, “I'm going to work on this area and I'm going to work on that area,” and never—

**Jason Calacanis:** Got it. You have a little territory, you keep it clean, and everything just interrupts.

## Balancing curiosity and skepticism

**Jason Calacanis:** Who's the right temperament? Is there a temperament or a type of person that is drawn to data science in your experience? For people who are considering a career in this, is it a certain type of person? Is it introverts, extroverts? Is it people who are puzzle solvers? Is it people who are methodical, grind-it-out people? What do you think makes for great data scientists? Is it creative people or is it rigid people or—

**Hadley:** I think to me, being a good data scientist is about balancing creativity and curiosity with skepticism. You want to bring lots of interesting questions to the table and interesting approaches, but you always, always, always want to be second-guessing yourself. Like, “I just found this. Does that really make sense? Is that true? How can I ask this question another way so I can double-check my own work?”

I think that tension between curiosity and skepticism is really important. And then the other part is being organized and methodical and making sure you've dotted all your i's and crossed your t's and made sure that, like, you've come up with a result once—can you run through your process again and come up with the same result again?

**Jason Calacanis:** Being methodical but also having this never-ending questioning and making sure that you're not taking something for granted, trusting in numbers.

![A wide view shows the two participants facing each other across separate tables, each with a laptop and microphone.](images/02390.jpg)

**Hadley:** Exactly. And I think it's easy to be skeptical when you get a result that you don't agree with, like—

**Jason Calacanis:** Sure.

**Hadley:** But it's really hard to be skeptical when you do get the result that you hoped for. And I think that's a really important skill, being skeptical, particularly skeptical when you see what you want to see.

## Recording predictions and testing investment decisions

**Jason Calacanis:** I'm trying to be better at predicting. What are the secrets to being good at predicting and knowing if you're a good predictor? Because my job as an angel investor is placing a bet and saying, “Hey, is this person going to win or not? Is this company going to win or not? Is this idea going to win or not?” I've started to come up with my own little techniques for it. But what do you think from a statistical point of view?

And prediction is a subset, I believe, of statistics. I could be wrong, but I've been trying to figure out prediction and prediction markets and how I can become good at spotting opportunities that other people cannot see. What's your advice for me?

**Hadley:** I think my main advice would be to record your predictions and then test them, and to do that in a thoughtful way. I think the biggest challenge when doing predictions is that it's very easy to fool yourself into thinking that you're doing a really good job of predicting. Because if you think, “Oh, I'm going to list all the companies I invested in,” then all of the most successful companies come to the top of your head and you're like, “Well, I did a great job.”

But you've forgotten, for these five great companies, there are a thousand other companies that you didn't invest in very well.

**Jason Calacanis:** Or that you invested in that didn't.

**Hadley:** Exactly.

**Jason Calacanis:** You have this, what do they call it, survivor bias?

**Hadley:** Yeah. I think being consistent, making sure you record everything and not just relying on the anecdotes.

**Jason Calacanis:** This is what I'm in the process of doing because I've been thinking about this superforecasting. I don't know if you saw this book, *Superforecasting*. I've been thinking about this forecasting. I'm starting to write down why I thought a company would succeed and why I think it could fail, and then why I made the decision to invest or not.

Here's my best reason why they'll succeed: this is a huge market.

![The man in a blue blazer gestures with open hands behind his laptop and microphone.](images/02519.jpg)

**Hadley:** Yep.

**Jason Calacanis:** And the founder seems really driven. This is the reason I think it's going to fail: the founder is a megalomaniac who is going to go off the rails and not listen to anybody, so there's a chance that he could go mad. Or she is going to give up because she doesn't have resilience or she does have resilience, whatever it is.

But listing both my pros and my cons, and then look back on them in five years and see if I had any ability to predict. And I'm looking back, and what I decided? I don't have the ability to predict. And you know what that led me to believe?

**Hadley:** What's that?

**Jason Calacanis:** I should just make bets. I should just make bets based upon people I know. Like, literally, I know smart people and I run in a smart circle, so I should just make bets based upon the people around me, not on what I think is going to work or not. And I've narrowed it down to if I think the person has drive, because if the person has drive, at least maybe if it's not working, they'll fight through it a little bit more than the next person. That's my whole investment thesis: is this person driven?

**Hadley:** That's what I've never really understood about hedge fund managers. You hear about the best hedge fund managers, but if there's 100 hedge fund managers just making decisions completely at random, of course the top 1% of them are going to do really well just by chance. They're going to be extraordinary.

**Jason Calacanis:** Exactly. There will have to be some extraordinary ones. How much of that is luck and how much of that is actual insight? I think people remember the luck, and that's the thing about being a hedge fund manager.

Let's say you have this hedge fund. If you get paid the year you knock it out, let's say nothing, nothing, nothing—a modest result up or down for three years, but then you have a year four where you hit it out of the park. In year five, they don't claw it back.

Let's say you win a billion dollars in year four and the first three years were marginal either way. If you make a billion dollars in year four, in year five if you lose a half billion, you don't give the billion back. You have to win the billion back to get any more. You get a new high-water mark, as it were.

But you can shut down your hedge fund and go take a break and then go do the next one. It's a very weird motivation, which is to make crazy bets. If you start thinking about it, these traders are incentivized to make outrageous moves because they get paid a percentage, and the percentage is bigger on an outrageous move, and there's no downside to not—

**Hadley:** For them there's no downside, yeah.

**Jason Calacanis:** Yeah, for society it's terrible. You lever up something 10x and you mix a bunch of mortgage-backed securities together and nobody knows what it is. Incentives are warped.

## Using data to understand people and society

**Jason Calacanis:** What question do you want to solve most? If you look at society, are there questions that you look at and go, God, if we had this data, we could probably solve for this? And we talked about education, where you want people to learn more. But are there specific problems where you're like, God, if we could get more data, if we had more data, we could end this suffering, we could solve these problems?

I'm trying to think about where you think data is going to take us in the coming decades or even in the coming century. We're not going to live to be 130 or 140 or 150, and I'm not sure how old you are, but if we did, what is this end of the century going to look like based on what we learn in data?

**Hadley:** I think in some way the questions that are most interesting to me are the ones that are about how humans work, how we think, how we learn as one example, but how can we be happy? How can we make decisions that benefit society as a whole? If technology gets better and better and eliminates more and more jobs, what do people do instead? How do we handle that? How do we—

**Jason Calacanis:** Employment, gosh, that's a big one.

**Hadley:** Exactly, yeah.

**Jason Calacanis:** Distribution of wealth is somewhat related. You have this abundance, how do you redistribute it?

**Hadley:** Exactly, and how do you make sure that life is fair for people so that when you're genuinely talented, regardless of where you start, you can end up somewhere good, so that we're not trapped in these calcifying strata of where your parents are rich, so you'll be rich, so your children will be rich and successful and so on?

I think, I don't know, that there's social mobility, and that comes into politics, and how can you get large groups of people to make the right decision that's collectively in their best interests? That seems to be a really challenging question.

**Jason Calacanis:** It does seem really challenging. If you think about people and the food they eat, they put on their bodies, and their incentives to do so, we have whatever it is, 50 million people in this country on some sort of food stamps or welfare, but those people happen to be the ones who are also suffering from diabetes, obesity, and eating poorly the most.

If the government's giving them food, what decisions are we making them? The government's giving them food and the food they're eating is bad for them. Wait a second, something's wrong here. Should the government be giving them healthy food, or the food stamps be for Cap'n Crunch or for kale? I don't know, it's a lot of—

**Hadley:** Yeah, I think one thing I heard a long time ago that I thought was interesting is that in most countries if you're poor, you're skinny, but in America if you're poor, you're fat. There's something profoundly—

**Jason Calacanis:** And by the way, I'm super offended. It's large and in charge. Just so you know, we don't want to call fat, we don't want to—

![Both participants gesture from their tables; the man in the red sweater is smiling.](images/02856.jpg)

The best thing in my life is when my friends told me I was a fat bastard and I was so embarrassed I lost weight. I think our society's gone totally backwards. If somebody gets fat, you're fat shaming them if you tell them they're a fat bastard. I want to personally thank my friends who told me I was such a fat bastard because it was embarrassing for me and I lost 20 pounds.

## Beauty, physics and the limits of data

**Jason Calacanis:** But also, even looking out from the planet, I always think about how you can look in, you can look out. Society is one thing, but then you're looking at brain science. They're doing this crazy brain project trying to understand the brain and replicate it in the EU. They're putting billions of dollars into the brain.

If we could ever understand our brains and understand consciousness, what is consciousness? It's crazy, like with the impact on artificial intelligence. And then if you think about the cosmos, what do we actually know? We're finding planets. We still don't know much about what's out there, and we don't know much about the energy needed to get out there, or we don't even know that much about time. Are we going to solve these problems with data, do you think?

**Hadley:** I would hope so. I would like to think so, being someone who works a lot with data. I don't know, like science is somehow—there's something really interesting, I think, particularly about physics. It's driven by both data and by some vision of beauty, like what theories are beautiful.

That's what somehow we're drawn to, but what does that mean, and is it reasonable to expect that the universe is explained by beautiful theories? I think that that's an interesting question as well.

**Jason Calacanis:** It's like the theories always turn out to have some level of beauty in it, and then it starts to get into your mind and consciousness: what is our perception of what beauty is? Because you start to think about it, it's beautiful in our perception. We find the beauty in it.

Then are we living in some sort of worldview of what our interpretation of beauty is, and then how does that affect how we look at the cosmos? Or is beauty innate in whatever this crazy world is? Does it make you believe in God when you look in the data? Or are you an atheist?

**Hadley:** I'm an atheist.

**Jason Calacanis:** You're an atheist. Do you think about, is there something that's going to be discovered in the data at some point that'll maybe change that? Is there something we could figure out?

**Hadley:** I feel like I—

**Jason Calacanis:** Is God in the data?

**Hadley:** It would be unreasonable for me to say no, there's nothing in the data that would change my mind. So yes, potentially data could change my mind.

But I think one thing that I think would be neat about meeting aliens would be to get that completely external viewpoint, seeing what some organism that grew up in a completely different set of constraints—would they agree with these ideas of the beauty of equations? It seems like math should be pretty universal.

**Jason Calacanis:** Their planet should have the same time, math, science. They should have come to some of the same conclusions on some continuum.

**Hadley:** You would hope, but just seeing what is the same and what is different. Just those two data points would be incredibly valuable.

**Jason Calacanis:** Yeah, if your lizard society that grew up, or your giant shark society on this all-water planet, what did you figure out that we didn't, and what did we figure out? I really think this is one of the most interesting reasons to be looking out in the cosmos. Yuri Milner is doing these crazy projects to try to find extraterrestrial life.

It's conceivable we're going to find evidence of it in our lifetime. I think that's the most mind-blowing thing that could happen in our lifetime—the finding, even if we don't contact them, just the knowledge that we found them. A dead system, a dead society, but we know it's there.

Is there anything bigger we could find? If we found God, I don't know what else we could find that would blow our minds more than another species or another life out there.

**Hadley:** But there are the unknown unknowns. There are the things that we don't even anticipate that maybe we'd find out. It may be mind-blowing, but we don't know at all. It's not even a possibility based on what we know now.

**Jason Calacanis:** Like *The Matrix*. That's why *The Matrix* as a movie was so inspiring to so many people. It's like, what if what we know is a simulation?

**Hadley:** To me that would be one of the most compelling reasons for the underlying elegance of physics, because someone's a computer programmer and they made all this stuff look nice in the low-level code. That would be a reasonable explanation for why there is this beauty in physics and elegance in the math: because someone else created it deliberately.

**Jason Calacanis:** Oh my God, I think you and I need to go see the sequel to *Prometheus* together. Did you see *Prometheus*?

**Hadley:** I did.

**Jason Calacanis:** I get the sense that we both have this kind of thing like, who made the engineers? And why? And what is the purpose of the engineers?

When you think about it, a lot of this stuff comes back to our parents and how did we wind up here? This concept of the parent-child relationship, and what is the purpose of all of this? It comes down to consciousness.

**Hadley:** I think it's interesting. To me it's also some questions that you simply cannot answer with data. I think it's also important to think there are so many things we can answer with data, but it's not a complete philosophy of life. You can't answer every single question you might have with data.

![A man in a red sweater gestures as he speaks into a microphone, with a sticker-covered laptop in front of him.](images/03197.jpg)

## From medical school to statistics and programming

**Jason Calacanis:** How did you get into data? Did you get into data because of these deep philosophical wonderings of the world?

**Hadley:** It was, honestly, a process of elimination.

![A wide shot shows two men facing each other across separate tables, each with a laptop and microphone.](images/03212.jpg)

**Jason Calacanis:** It wasn't causation, it just happens to be a correlation that you think about the big things.

**Hadley:** Out of high school I started off in medical school.

**Jason Calacanis:** Oh, really?

**Hadley:** Yeah.

**Jason Calacanis:** You wanted to be a doctor, ambulance driver, what?

**Hadley:** I wanted to be a doctor, which now, looking back at it, seems really strange because I don't fundamentally like people. I like talking to people, but the idea of a job where I have to talk to people all day, to me now, seems awful. What I like doing is—

**Jason Calacanis:** You just described my entire career.

**Hadley:** I'm not saying it's a bad thing, but for me that is not what I really enjoy doing.

**Jason Calacanis:** Don't worry, the interview's almost over. We're going to make it through. But you're an introvert, right?

**Hadley:** Yeah, exactly. What I like doing is sitting by myself and thinking about things and coding, which is very much not what a doctor does.

**Jason Calacanis:** Then you found this—

**Hadley:** I crossed medicine off my list and I went back to what I'd enjoyed in high school, which is statistics and programming, and that was a match made in heaven. I feel incredibly fortunate that that's what I'm interested in, given it's skyrocketing in popularity right now, and I can ride that.

**Jason Calacanis:** Timing is so much of career. At another time they would have looked at you and been like, “Get out of the room. We don't really care about your opinion because of the statistics.”

You know what you would have been? You would have been the guy in *Moneyball* two years earlier who said, “I think I have some players who we should draft,” and they said, “Get out of here, kid. We're not drafting based on your cockamamie calculator. Are you crazy?”

But it is interesting when you think about it on an evolutionary basis, introversion versus extroversion. People who get their energy from the quiet and the thinking versus the people who get their energy from the exuberance and the interaction. I think I was 84–86% extrovert on my Myers-Briggs. Do you know what you are percentage-wise for your introversion?

**Hadley:** It's pretty high.

**Jason Calacanis:** You might be the mirror.

**Hadley:** Although it's interesting, I think I'm about average in terms of how much time I spend socializing with people, but three weeks out of the month I'm at home and all I do all day is program and I don't talk to anyone. Then one week out of the month I travel and I do talks and I do courses and I talk to people like you, and I'm talking to other people eight or ten hours a day.

**Jason Calacanis:** Yeah. That's what I hear from introverts, is it becomes exhausting. They have to recharge their battery, like, “Oh my God, I have to talk for eight hours today.”

**Hadley:** I have the three weeks of not talking to people to—

**Jason Calacanis:** To look forward to. You know what it is? Introversion and extroversion, I find, is a yin-yang, it's a balance kind of thing.

Even myself with the massive extroversion, when I get out of this conversation, I'm so inspired, I'm going to write for an hour, I'm going to read. Talking to you makes me want to search the internet and look up a bunch of stuff and watch *Prometheus* and do all that stuff. It gets my battery recharged, and then it makes me a little bit introverted, where I want to go off into a corner and maybe think about stuff and get a little bit more contemplative.

It's really interesting on a species basis, because now we live in a post-being-eaten-by-saber-toothed-tigers and fight-or-flight, and I wonder what this introversion-extroversion thing—

The introverts create so much in society, and extroversion I guess does in some way help society. It helps the introverts talk to each other, talk to other people, communicate ideas and spread—

**Hadley:** Yeah, exactly.

**Jason Calacanis:** Communicate ideas, exactly, spread memes, right? You get the Steve Jobs out there and then Jony Ive in the lab. It's a very interesting thing.

Listen, it's turned into a philosophy discussion. I thought we were going to have to talk about statistics. Now it's turned into philosophy and is there life on other planets and what are we in—

## Automation, jobs and basic income

**Hadley:** I think Sam Altman at Y Combinator said they want to do a research thing where they want to pay somebody for five years to study basic income, which I found super interesting, because this keeps coming up: when jobs go away, what happens?

For the last three years I've been reading about basic income on the internet, alone at night on Wikipedia or other places. It sounds like in Denmark and Norway and a couple of places they've had referendums and they've been thinking about this, because I think everybody in technology sees the writing on the wall that jobs are going to go away.

We've already got a bunch of people who have given up on having jobs. It makes sense that AI and the self-driving cars, a lot of these jobs are going to go away and people are putting up this front that they're not. I think it's a black swan event that's—

**Jason Calacanis:** You think it's a black swan event around the corner that jobs go away or a large swath of jobs goes away?

**Hadley:** Yeah, either that or the people rebel and the technology sector gets cursed away.

**Jason Calacanis:** It could become like that.

**Hadley:** Yeah, I don't know. When I talk to high school students who are thinking about, “What should I do in my career?” I think if you're thinking about what career you should start doing now, you need to think about careers that only humans can do.

For example, I think if you're going to be a doctor, do not go to be a radiologist, because radiologists are already completely outsourced. You can be a radiologist anywhere, and I think the next step of machine learning applied to radiology, that's 10 years away. Forget about that.

What about open heart surgery? At a certain point, the robot's going to do a much better job at LASIK, and then it will, like, okay, did your LASIK better, you trust the robot better for LASIK. Okay, your root canal, yeah, the robot's better. Okay, now what's next? Oh, setting a broken arm, yeah, robot's better. Oh, open heart surgery, of course the robot's better.

But I would be very surprised. The art of finding out what's wrong, that conversation between the doctor and the patient to find out why are they here, what's wrong, and what to do about it, I think that process is really hard to solve.

**Jason Calacanis:** I wonder if big data against the statistics coming in and you describing your symptoms through an AI-type questioning or even a decision tree. I wonder if you went with the statistics as outlined, if you would get a better result than a doctor on average, or what percentage of doctors would the statistics make a better decision on what?

For some percentage of doctors, for sure the statistics are better, and then for some of them they're going to have something there. When you look at chess or poker players, some games—I think what it comes down to is some games are solvable, and chess is one of them. Poker is not one of them because you have incomplete information.

You play poker or chess? You should take up poker. That would blow your mind because that is trying to solve a problem where you have incomplete information. It's mind-blowing.

**Hadley:** The irony is, the only thing I gamble on is slot machines, the thing that is totally rigged and predictable what you'll win or lose.

![The man in the red sweater smiles slightly behind his microphone and sticker-covered laptop.](images/03641.jpg)

**Jason Calacanis:** You like the sound?

**Hadley:** Because it's the only thing where anything else starts turning into work. If I was going to play blackjack, I'd have to learn the optimal strategy, I'd have to learn card counting.

**Jason Calacanis:** You like the idea of turning your brain off and pressing the button and watching ding, ding, ding. You like the sounds. Okay, that's good. It's a Pavlovian thing.

It's like high and low. For you, you're like the professional chef who works at a Michelin-star restaurant and you eat an In-N-Out Burger and you revel in your In-N-Out Burger. That's your In-N-Out Burger. That's all. There's nothing to be ashamed of.

It's like me reading *Us* magazine. It's like the guy who writes the opinion page in the *Wall Street Journal* sneaking *Us Weekly* onto the plane and reading it inside of the *New Yorker*. Not that I've ever done that.

Listen, I like this guy. You and I could have a bromance, I think. It could be a pretty cool thing because you're smart and we're mirror opposites. You're smart and you can program and an introvert, and I'm an extrovert and I'm stupid, so you can make me smarter.

But poker, I'm telling you, I'm sure where you live there's some card rooms. This would be an amazing thing for you to do and try to figure out the game of poker, position, statistics, because it would bring something to you of having to read people, which is very much looking them in the eye, trying to figure out their facial movements and what's motivating them and what's motivating them now that wasn't motivating them two hours ago.

How has their chip stack changed and their effect on the behavior? Did they win three hands in a row? It's like a Pandora's box of figuring shit out. Poker, that's my recommendation for you, Hadley.

Yeah, he's like, whatever. Play in the low-stakes games and then go into the high-stakes games, and I bet you you'll be a net positive player for sure, for sure.

Is RStudio hiring data scientists? You're probably always hiring.

**Hadley:** We make tools that data scientists use. We don't tend to hire data scientists. We're hiring a—

**Jason Calacanis:** What is it, rstudio.com?

**Hadley:** Oh yeah, rstudio.com.

**Jason Calacanis:** Go to rstudio.com, check it out, and Hadley Wickham on the Twitter, and he's got his official website, had.co.nz. What a cute domain, had.co.nz, and he's github.com/hadley for you developers out there. You can see his commits.

**Hadley:** Yes, although GitHub's down right now, I think.

**Jason Calacanis:** What?

**Hadley:** Yes, it's—

**Jason Calacanis:** Is that a first?

**Hadley:** Yeah, it's rare.

**Jason Calacanis:** GitHub down, hmm. What's the world coming to?

Listen, this has been an amazing episode of *This Week in Startups*. Thanks to Emmy Award-winning producer Jackie and WeWork for hosting, our sponsors and partners, Bryce, my chief of staff, Ashley, my EA and my Pepper Potts, Luke and Matt and Angelique, welcome to the team, Jake and Jackie, and Charlie and Troy, my little special projects in training. Welcome to the team.

We'll see how you do. No guarantees. I'm looking, I'm watching Charlie and Troy. I'm watching always your work. We'll see you next time. Bye-bye.
