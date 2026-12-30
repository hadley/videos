# R in Production

My name is Dorota Rzepka, and I'm a lead organizer of the New York City chapter of R-Ladies. So I'm going to give you a little overview of our chapter and also R-Ladies Global in general, and then I will hand it over to Federica to introduce the Rome chapter and also introduce our presenter who'll be joining us shortly. So it's a collaborative event between two R-Ladies chapters, which is always fun and exciting.

All right, so let's start with just what is R-Ladies in general. So R-Ladies, also known as R-Ladies Global, is a worldwide organization that promotes gender diversity in the R community via meetups and mentorship events, and we always try to keep it as friendly and safe an environment as possible. It's also been sort of shifting recently from not just R specifically, but just programming in general. I think that's in general where the world is headed, so it's good to think about other programming languages as well.

So the mission is to promote and include more women and non-binary programmers, coders, developers, speakers, and leaders. And the goal, the message, and the motivation behind this is that more diversity and equity and inclusion of people who are developing R packages and R code will lead to a better community and just more progress in general.

And the R-Ladies Global community is very large. When I looked earlier this month, there were 219 chapters across 63 countries and almost 4,000 events that have been created, which is just amazing to think about how wide of a reach there is across the globe. If you are interested in starting a local chapter of R-Ladies Global, it's fairly easy to get started. You can either email R-Ladies Global directly at info@rladies.org or you can ping them on social media. They're usually very responsive.

So now a little bit more about my specific chapter, which is the New York City chapter. So our chapter has a co-organizing board that's made up of, I think, nine people at this point. It's quite a large board, but that's because we do have over 3,100 members, so our events can get larger. And so we do our best to host monthly meetings both in person and online, though it's been mostly online in recent years. And you can contact us very easily, either visit our website, rladiesnyc.org, or you can reach out to us via email, nyc@rladies.org.

And yes, our co-organizers are these wonderful ladies and persons that just do very interesting works. Some do bioinformatics and biostatistics, others studied and got their PhDs in very niche, specific areas, so it's just wonderful to be a part of a chapter and to help drive this wonderful community.

A little bit of the timeline overall. So R-Ladies Global was born in San Francisco back in October of 2012, and then a few other chapters popped up over the years across the world, and the NYC chapter was born in November of 2016. And then it's been eight years since then, and there are so many more chapters all over the world that we've grown so much even as an individual chapter as well.

And here is a visualization of that growth. So we now have, again, when I made this earlier this month, we had 3,155 members, and we've hosted a total of 110 events. And so our growth has been pretty steady over the years, which is always really nice to see. And we pulled this data directly from Meetup using a package called `meetup.r`, which was fun to play with.

And yeah, you can feel free to join us. Like I said, we do a lot of online events, so if you are in other parts of the world, that's totally okay. We typically host meetup talks or panels. We also try to attend conferences and workshops, and we do book clubs and also networking and socializing events, and those tend to be in person, but everything else is mostly online.

And ways to get involved with the New York City chapter is obviously attend our meetups, and you can also follow us on our social media channels. You can join our Slack channel and ask for resources or share resources, share job postings, things like that. You can write a blog post for us, which we would love if you are interested in just getting some practice with writing about R or programming or data science or data work. You can also organize. You can submit a talk idea for us, and we'd be happy to help you develop that and give you a platform.

So share and attend and join and participate. That's the best way to be a part of this community. And as promised, here are our social media handles. We are on Mastodon, LinkedIn, Twitter, formerly Twitter, now X. You can also email us directly, and then if you are interested in joining our Slack, you can send us an email, and then we'll share instructions for that.

And I believe that's everything for my slides. Any questions, anything else I see in the chat? Someone mentioned that you've learned a lot from R-Ladies chapters. Yes, it's a really wonderful community to be a part of. So I think with that, I will stop sharing and I'll hand it over to Federica. Thank you.

Thank you very much, Dorota. Thank you everyone for joining us today. It's now time to hand the floor over to our esteemed speaker tonight. We have the honor of hosting Dr. Hadley Wickham, Chief Scientist at Posit PBC, formerly RStudio, and a renowned figure in the world of data science.

Dr. Wickham is not only an adjunct professor of statistics at the University of Auckland, Stanford University, and Rice University, but he's also the mastermind behind some of the most widely used tools and packages in the R programming language. His contributions to the field have revolutionized the way we approach data analysis, visualization, and software development in R.

So tonight, Dr. Wickham will be talking about R in production, sharing insights and best practices on how to deploy R solutions effectively in real-world environments. So without further ado, please join me in welcoming Dr. Hadley Wickham.

Thanks for having me, everyone. Let me set up my sharing. Okay. Hopefully you can see my presentation now and the chat.

Okay, so I wanted to talk about R in production today, and so I'm going to start off with kind of a broad overview of what I think that means. And then I thought it would be fun to work on some code that I have in production because I think it's a great example of code that, even if you're not inside a company, even if you're just learning R or in school, still this is a great way to kind of practice some of the same skills you'll need to put code in production and maybe, if you have the same problems as me, solve one of your problems as well.

So what is R in production? I'm not entirely sure what it is yet, but I can tell you what it's not. Typically, when you're putting code in production, it's code that's sufficiently important that you're not going to run it just once. You're going to run it maybe again and again and again.

And maybe that's because you've got a new dataset coming in every now and then, or maybe it's because you've got new data coming in every day and you want to run your Quarto document, produce a dashboard, and then send that to your boss every, maybe every Monday morning. So your code is not going to be run just once, but it's going to be run multiple times, potentially over months or years. And that's going to introduce some problems and some challenges both in the way that you think about your code and the things you need to do in your code.

The other thing that's really important about in production is that code in production is typically not going to be running on just your computer. It's going to be running on a server somewhere. And so there's, I think, a couple of differences there. The first is if you're using Windows, that server is almost certainly going to be a Linux machine, and there are a bunch of differences, small but annoying differences between Windows and Linux, that you're going to need to learn about.

It's also typically going to be configured as a server versus your personal desktop. So your personal desktop probably uses the language that you speak, it probably uses the time zone that you're in, and when you move to using a server, it's going to be using probably English or the ASCII locale, and it's going to be using some standard time zone.

The other big challenge with running code on another computer is what happens when something goes wrong. Like, it's hard enough to debug your own code on your own computer when you can kind of put a browser statement in, you can do some little interactive experiments and figure out what's going wrong, but now your code is running somewhere that you can't interact with. And typically, it's going to take maybe five or 10 or 30 minutes to do an iterative cycle, and that's long enough that half the time you send the code off to run, you go and do something else, and then you've forgotten what you're doing when you come back to it. So that's the second challenge: it's not running just on your computer.

And the third challenge is typically in production, your code isn't just you working on it; it's a team of people. You've got a bunch of data scientist colleagues who ideally need to be able to understand your code and you need to be able to share work with.

But also, you might be getting data that's produced by data engineers in your organization, you might be producing some kind of API that other developers in your organization are going to use to get model predictions from, and you're certainly going to be sending the results of your analyses, whether those are Quarto reports or Shiny apps or something else, to the decision makers. And those introduce another set of challenges.

And so today I'm going to focus on the first two because these are ones that I think you can simulate reasonably well even if you're not in an organization where you're putting stuff in production. And because I think, if you're still a student, if you're just getting started with data science, having some of these skills to be familiar with so you can talk about them in job interviews is really, really useful because it means that once you get a job, you can hit the ground running. You can get data, you can do stuff with it, and then you can automate that whole process.

And so I'm going to show you a demo that's kind of motivated by my use of TikTok. And one of the people I follow on TikTok is this artist who produces these really cool sculptures. And I was like, “Oh, this is really cool, I would love to own one of those.” And so I went to his website, and of course, this artist's name is Weston Lambert, and of course, every single thing is sold out.

And kind of the reason it's sold out is because he's got like 600,000 followers on TikTok. So it's not so surprising. I don't use TikTok that much. When he posts something new, I'm like, “I don't know about this.” But I really wanted to buy one of his pieces, and so I thought, well, let's solve it.

And so that is what I'm going to show you today, my kind of production script that's going to regularly scrape his website and then notify me whenever something new goes on sale. So this is very much kind of a production-type thing. You're going to run something regularly and you kind of want someone to make a decision or take an action at the end of it. So I think it's kind of a good little microcosm of production, and we're going to take a look at it.

It's available on my GitHub. I'll just drop that in the chat for you all. And I'm going to show it to you, and then it's not very good, so I am ambitiously going to try and improve it live in front of you all, and so hopefully I won't get too stuck, or if I do, you can give me suggestions to get me unstuck.

So I have this open in RStudio, and the first thing I'm going to do is use the rvest package. And the rvest package, if you haven't heard of it before, it's a package for basically turning websites into tidy data frames.

So I'm going to go to his website, Weston Lambert, go to the available work page, which has now basically nothing on it apart from a custom stand, which I don't know why anyone would just want to buy a custom stand, but I can take that and then I'm going to read the HTML. And the way you work with rvest is you select things using CSS selectors.

So CSS stands for Cascading Style Sheets. It's the language that web developers use to describe how things should be styled. Like, this should be a big black font, or this should be pale gray except when you hover over it. And the nice thing about CSS selectors is they also give us a way to identify elements on the page.

Now, because this just updated since when I looked at it yesterday, it's not going to be particularly exciting because there's only one product available, but hopefully my code will still work. So basically what I'm saying is, give me—and let's just, if I can look at that, I need to remember how to look at the source code. You can't see what I'm looking at because I'm trying to bring it back. Okay.

So one of the things I'm going to try and show, if you ever do any web scraping, the thing that's really useful is this thing called the browser developer tools. So I'm going to right-click on this thing, this image, and we can kind of see all the HTML.

You don't need to know too much about HTML for this purpose, but the idea is that HTML is a tree, and so we're going to try and find something in this tree that might be useful. And when we kind of look up here, we'll see there's this division of the page with an ID called product list. Right? And so that seems like a fairly good place to start.

And so the way you select something with an ID is to put a hash in front of it. And so this is going to give me that element, and then I know everything inside of that is going to be a link, and a link is an `a` tag. So I can look at these products now, and unfortunately, there is only one. This would have been more exciting yesterday.

But now I need to look at this element, so let's see what this `a` is. Let's see what's inside of it. We need to try and figure out, like, where is the price? So you can see down here, oh, this is kind of useful, it's got a class called product price and it's got a class called product title. That's pretty suggestive.

So I can use another selector. I'm going to say find all the elements with a class of product title and extract the text. That gives me custom stand, and I can do the same thing with the price. The price has some extra text and it has some dollar signs, so I just strip all those out and convert it to an actual number.

And there's lots of other ways I could do this. In particular, this would be much easier if I could use readr because I could just use readr `parse_number()` and that would do that all for me. But one of the things that's interesting about code in production is that your code's going to run somewhere else, right? And that means all of the packages you need to run that analysis are also going to need to be copied somewhere else. So when you're running code in production, minimizing the number of packages you use is really going to make your life easier.

And I notice a few people are asking in the chat about my little arrows and triangles here. This is actually a font that I use, which I forget where we set that—Appearance. I'm using this font called Fira Code, which provides ligatures.

So ligatures are kind of custom displays. So if I put a space in between them, you can see that's just a regular vertical bar and a greater-than symbol. Similarly, this is a less-than sign followed by a minus, but Fira Code just makes that look a little bit nicer, with the unfortunate side effect of confusing people when you show them your code.

Now, unfortunately today there are no sold-out items, so you're going to have to rely on the fact that I figured this out earlier, that when they're sold out, it happens to have an element on it called sold out, and then also I can figure out where the link to the actual product is. So I found out all these different variables, and I should say I think the scraping isn't kind of the main point of this talk, but I'll point you to a talk, if I can remember where it was, that I gave about this recently.

Oh my god, I create so many. We got so many functions. So if this is kind of interesting and you do want to learn more about web scraping, this is a workshop I gave a couple of months ago that will help you learn a little bit more.

Okay, so where are we? So what have we done? I've now taken each of those pieces and I put them all together in a data frame. So this is not very exciting because there's only one row.

But in principle, what I want to do now is say, well, let's take a look at the products I saw last time, which I saved as a CSV file. And so last time there were these 10 things for sale, also mostly sold out. So what I want to do is find which ones are new and are not sold out. And so I'm using this link as kind of a unique identifier, right? So I'm saying if I've seen it before, don't tell me about it again.

And so what I'm going to do is find all of the rows where sold out is missing, so they're not sold out, and the link is not present in the last set of links. So this should find—I should add a comment here—find all products that aren't sold out I didn't see last time.

And then, if there are any products, I'm going to create a message, which didn't work. And now I have to figure out why didn't that work. And let's just try one of those. So that worked.

Oh, I see, when I looked at old, there already was a custom stand. Okay, so this is doing the right thing. It's saying there are no new products that you haven't already seen because this custom stand was on sale last time you checked it.

But I'm going to update the `products.csv` file, and now since this is on Git, which you can't see in the share, let's just see if I can change that quickly. So on the Git pane now, effectively what I would do is update products data. And actually, before I do that, I should probably just make sure—I should have done this when I started, but I probably want to get the latest changes.

Okay. So now there aren't actually any changes in Git because, which I'll show you shortly, I actually have a GitHub Action that is running this automatically. But this is the basic idea. So what have I done? I scraped the website with rvest, you saw that, and I created a tidy table of data.

The next thing I'm going to show you is how I repeatedly rerun this. So if we go to the GitHub site and we look at the commits, you'll see this repo actually has 319 commits in it. Most of them have the same not very useful title. But if I look at one of these, you can see this is updating the CSV file with the changes to the website.

So just having this, just this alone is quite useful, right? Now I've converted a website into a CSV file and I'm tracking the changes over time with Git. So now at least you could look at this and kind of say, well, how often do things actually sell out? How often does he add new mystery sculptures to the website? Or you could maybe start to do some more analysis like, well, if I want to look at his website, what time should I go to make sure the new products haven't been sold out yet?

And the reason this works is I use a GitHub Action. So GitHub Actions are something that are free for everyone to run on open source repos at least, or publicly available repos. And I've set this one up to automatically run. What this means is every three hours.

So every three hours, what's it going to do? It's going to check out the repo. So this is kind of common when you're running something in production, often you're going to start with a completely blank slate. You just get given a Linux machine that has nothing on it basically.

So the first thing I'm going to do is check out my code. Then I'm going to use some code that we provide through the r-lib actions repo that's going to install R. So every time this runs, we're going to install R. We're going to check out my code and then install R. Then we need to install all the dependencies I need for my package, and now I can actually run that script.

So that's not quite enough because I also need to check that back into Git. And I wish I could tell you how I got this code, but I can guarantee to you I did not write this myself because I do not remember doing that. And I don't remember why I need stuff like this there, but I think I wrote a comment here that this was the kind of idea that I copied from Simon Willison, and he used a slightly different approach but a pretty similar idea.

So what's going on in this script? I start with a completely blank slate. I'm going to get my code out, I'm going to install R, I'm going to install all the dependencies I need, I'm going to run my script, and then I'm going to save the results.

And if you go back enough in time, there's 300 commits here. I don't know how far you go back—a while, quite a while. So I guess this has just been running for a while. Okay.

You can see there's a lot of initial commits where there's quite a lot of iteration to get this working correctly. But I eventually got it working correctly, and once it did, it just has been running tirelessly every three hours, updating whenever the site changes for the last eight months.

So I see Philippe in the chat asks a good question, which is: how does it figure out my dependencies? I actually created a `DESCRIPTION` file here, not because this is a package, which always has a `DESCRIPTION`, but just because we've got some easy tools to install dependencies if you do have a `DESCRIPTION`. I think one of the downsides of this approach is it's going to install the latest version of your package. It's going to install the packages that are currently available on CRAN, which is not a great idea.

So the other thing it's supposed to do is send a push notification. Unfortunately, this push notification, I never actually got it to work, but I did a little exploration yesterday and I think we can change it to work. I realized a couple of minutes ago my goal was to do this push notification and then show you on my phone, but I forgot that I also use my phone as my webcam, so that's going to require some gymnastics.

But I'm using this repo from John O'Carroll to send it using this free website called ntfy, whose only feature is that it's free basically, and it does just what we need. And ntfy is basically public to everyone, and so the way we get around that is we create a topic name that's basically just a random name. So you can sign up for these notifications if you quickly copy this URL down. I'll put it in the chat actually, it's not a big deal.

And now from R I can run some code and run that. Oops, I think it—oh yeah, because I need to install this. Run that. And then hopefully I got a link, I got this notification.

And so the cool thing about this is, as well as being a desktop app, it's also an iPhone app, so I actually get a push notification. So I got it to my watch, which I can't show very easily, but you can see I've got a notification. I'll hold my watch at the right angle. I got a notification on my watch telling me that something has happened on that website.

So I think this is pretty cool. I've now got all the pieces in place so that when something changes on this website, I'm going to get a notification and I can actually go and use it. And that did in fact work successfully for me, and I purchased this sculpture which I really, really like.

Okay, so that's the code. So let's maybe just talk a little bit more about some of the challenges you'll face when putting code into production, and then depending on how long that takes, we can kind of come back and maybe make some improvements to this code.

So let's think about some of the challenges based on this. And for this particular example, I'm going to ask you to imagine that you're a data scientist working for an ice cream store. And all of my images are drawn by ChatGPT 4, which is notoriously bad at words, so please enjoy the terrible spellings as we go.

So you're a data scientist for an ice cream company, you want to help them predict how many ice creams they're going to sell tomorrow, maybe based on how many ice creams they sold today and the weather forecast for tomorrow. And so you've written a bunch of R code, you've fit some models, and you've made a nice Quarto notebook, which I love the variables that it's decided are important, which is like humidity—well, maybe that's a good one—and holidays, that's probably a good one. I've got no idea what sims pop is or seemer or commas or sure.

But you've made this wonderful notebook and now you want to run this every day so that the people in charge of making ice cream in your organization or shipping it out to the store. And so now you want to create this kind of productionized process that every day you're going to try and do exactly the same thing.

And so what are the challenges to doing that? Well, the first challenge is that the data is going to change. I mean, hopefully, I think this is probably the most obvious, right? That in winter sales of ice cream are likely to drop. But if you don't have data about winter, like if you don't have enough data going back into time, the first time you see something unusual like that, you're going to get bad predictions for tomorrow.

Another thing that might happen is that the schema of the data might change. So the schema is kind of the definition of the data, like what are the variable types, what are the variable names. So maybe you've been working with data like this. Obviously your company does not make weather forecasts, right? So you're downloading this from some API somewhere on the internet, and one day it changes.

So what I want you to do is just take a minute, think about this stuff, you might put ideas in the chat if you want. Like, what's the difference or what are the differences between these two data frames and what do you think the impact on your code is likely to be? I haven't shown you any code, I want you to imagine what do you think these changes are going to do.

So let's just take a minute and what I want you to do, see if you can identify the three differences and think about what's the impact going to be. See lots of ideas coming up in the chat. Thank you. I've got them all.

So what are the differences? So the most obvious difference is that temp and temperature have changed. Temp has changed to temperature. So what's the likely impact of this on your code?

You're probably going to get an error message, right? Which is good. Which is kind of the best thing that can possibly happen compared to some of the changes we'll talk about next. So that's good because it tells you that the format's changed and you're going to have to go back to your code and fix it.

What else has changed? Well, we've changed from a date format, the ISO 8601 date, which is used commonly in Europe, to month-day-year format, which is used commonly in America. So what might happen here? I think you've got a few different options.

First of all, your code might just error because you've hardcoded that you expect it to be in year-month-day format. It might just work because it's automatically guessing the date types from the column. Or in the worst possible scenario, it might guess that these are day-month-year data.

So in this subset of data, these are all valid dates. This could be the 5th of January, the 5th of February, the 5th of March, the 5th of April, which, you know, as humans looking at this, we'd likely say that that seems implausible. This is definitely year-month-day. But if you're very unlucky, it might automatically guess the wrong date and now you're just going to get nonsense. Your code isn't going to error, it's just going to get bad results.

And that's the same thing that might happen, that's almost certainly going to happen, with the last one where it's changed from Celsius to Fahrenheit. Like, this is still a number, it's still a valid number, but if you've fit your model on Celsius and now you're giving it Fahrenheit, you're going to get terrible predictions out of that. And you're not going to know that, right? It's not going to throw an error, you're just going to be getting really bad results out of that.

And so that's kind of like the worst possible scenario for code that's running in production, right? It doesn't error, it just silently gives the wrong results.

Okay, so those are the first two challenges. Like, you might get data you've never seen before, or another place this might arise, for example, is maybe originally the ice cream store only opened on the weekends and now it's also open on weekdays. And so you might get new data, maybe the day of the week is a variable that's important, and now you're going to get new days of the week you need to make predictions for.

The schema might change, or maybe one of your dependencies changes. So maybe there's a great new version of your favorite package that comes out and it adds a bunch of cool new features that you love and think are amazing, but it also breaks one of your existing plots because something no longer works. Maybe that's because you were relying on a bug, maybe it's because the ggplot2 developers made a mistake, maybe they made some deliberate change, but for whatever reason your code no longer works because you are installing the current version every day.

Now there's a really good fix for this and that's to use renv. Let's see if I can do that quickly just to show you. And the basic idea of renv is it's going to capture all of the versions of the packages that you're currently using.

So there's one package here, rvest, and one package here that I'm using, Notify, but it captures all of the packages that those packages depend on as well. And it records all that information in a lock file. And now in my GitHub action, instead of `setup-r-dependencies`, I could use `setup-r` something else, something I've forgotten, and I will just quickly look that up. Here's that action: `setup-renv`.

Okay. So I've changed this so there's now an renv lock file. If I look at that lock file, it's a JSON file, but most importantly you can see it's got the version of every single package I have installed. So now when this runs on GitHub, it's going to run exactly the same versions of those packages even if new packages are released over time.

So by and large, like, dependencies changing I think is kind of a solved problem because you can just capture all of the dependencies at one point in time using renv, or there's some other similar tools, but I think renv is my favorite.

Another thing that might change is maybe the entire platform changes. So maybe there's a new chip that comes out and maybe there's some difference in how it does linear algebra and it gives slightly different results to your model, or maybe the operating system changes, or maybe the C libraries that the packages you use depend on change, or maybe the version of R or Python changes.

This is much, much, much less common, particularly these days, but there've been some particularly famous examples in the past where, like, I remember something I guess like 20-plus years ago where an Intel chip had a bug in its math operations, so a bunch of people got incorrect results in their scripts. So this is not very common, but good to be aware of.

And the way that people tend to fix this or solve this problem in practice is to use containers. This is why you might have heard of containers: that basically just captures an entire operating system in a box. You can just ensure that every time your code runs, it's running on exactly the same version of everything.

The other challenge that you might face is the universe might change. So in the case of an ice cream store, like, maybe it's because your shop changed location. And obviously, like, if it's now on a beach instead of in the city, like, the sales patterns are likely to be very different. But your code is just going to keep going, it's just going to keep producing, it's just going to keep fitting the model that worked for you originally.

Maybe that model isn't fit very well, but it's not going to give you good results. And worse, it's not going to give you a clear error that says, hey, the model's wrong, because models kind of by their very nature can't do that.

And so you might have heard of terms like concept drift or model drift or data drift, but I think the basic idea is that, like, a model is by its very nature imperfect, it captures reality imperfectly, and it captures it best at the time it was fit. And as you get further away from that time, like, more and more little errors are going to creep in.

So even if nothing major changes, like if you only fit your model once and make predictions from it, those predictions are going to get worse and worse over time because you've somehow implicitly fit, like, a Taylor series approximation to the universe, and as you move away from that approximation point, it's going to get worse and worse and worse. And the way you kind of resolve that is you can't just, like, set and forget a model, you're going to have to regularly check it.

In the case of, like, my little production thing, I think what the universe changing would look like is this looking different, like the structure of the HTML page changing. And the way that rvest works is if it doesn't find anything, if I deliberately introduce a misspelling, it's going to report nothing here.

So I think this is something in my code here: what I really should be doing is saying, like, if `length(products) == 0`, I need to throw an error. And that means my script isn't going to continue running even though the structure of the website has changed and I'm now just getting nonsense results.

And the nice thing about doing an error like this is that when you are running R in batch mode, so if you remember in my—oops, I have this open here—in my scraping script, it calls `Rscript`. And if you call `Rscript` instead of using R interactively, whenever there's an error, it's basically going to quit and it's not going to run any more code. And when that quits, it's going to notify GitHub Actions and then that will give you an error that you get notified about through your GitHub notifications.

So a lot of writing production-ready code, I think, is thinking about, like, how could the inputs to my code change in such a way that the code still works, but it gives me nonsense responses? So another thing that maybe you could do here is something like if the price is less than zero and at least encourage you to come and, like, take a look at that problem.

The last challenge of, like, repeatedly running code in production is that over time your requirements are going to change. And in some ways, like, the best and worst thing that can happen to you as a data scientist is if, like, something you've done, some dashboard you've created, some model you've fit becomes so important that the executives in your company start to rely on it.

And that's awesome because your work is having a very direct impact on the company, but it also means those people are going to be looking at it and emailing you with requests to change it. And I don't think that's a problem necessarily, but I think dealing with that kind of iterative flow of requests is not something that data scientists tend to be trained in. It's not something you learn in university.

So how do you keep track of those? How do you make sure that you continue doing the work that is important to you as a data scientist even while you get requests from several layers above you in the org chart to do things urgently? How do you balance that? How do you balance working on the things that are important versus the things that are urgent because someone else farther up in the org chart than you really wants them?

So those to me are kind of the things you need to think about when you're writing code that's running long-term. So let's just take a look at this. We've already kind of seen an example of the data changing, right? I looked at that today and there was only one product there, which made this much less interesting than it might have been.

The schema, I mean, maybe in this case it's kind of hard to say whether it's the universe or the schema that's changing if the HTML structure of the website changed. So one thing that makes me a little bit more comfortable about scraping this, as you can see, it's powered by Squarespace, which is a big website that powers tons of websites. So I kind of know behind the scenes this is all automated. Someone's not manually handwriting this HTML.

It's likely to be generated by code and it's unlikely for that code to change in the short run. It might change in the long run and that is why I really should add code like this to check that it hasn't, because otherwise my code will just continue working, return a zero-row data frame, everything else will work, but I just don't get any notifications.

So we can protect against changes to dependencies, as I said, by using renv, which basically works by recording all of the changes. I've already protected against changes in the platform because in my YAML file, well, I've almost protected against it because I say run on Ubuntu latest. And so this is the container, this is the operating system and all the system libraries that GitHub is going to use to run my code, and we can maybe figure out exactly what that means and how often that changes.

So I could actually, if I wanted to be safer, change it to a specific version of Ubuntu. So now rather than using the latest released version of Ubuntu, it'll always use Ubuntu version 20. And in this case, I don't think it's that important because it's very, very simple code. It's kind of very easy to see what might go wrong and I don't think the operating system is likely to impact it.

And operating systems change relatively slowly anyway, and I don't expect to be running this script for years on end. But again, this is something I could do. I could lock down a specific version of the operating system to isolate that from the source of all possible changes.

So that's the platform changing. We also talked about the universe changing. In this case, the universe changed because I successfully purchased the hardware that I wanted to purchase and then the script is no longer useful. That's, I think, a not uncommon result of a data science project, right?

Sorry about that. I just lost power. But I'm back. Hopefully we will not lose power again.

Okay, let me share my screen again. Oops. So we talked about the platform, the universe. Yeah, so in this case the universe changed. The data analysis in production had the desired effect and I could now effectively wrap that up, right?

Not super uncommon. Sometimes you do analysis just to, you know, get something to change. It's changed and then you're done. Or maybe that was the requirements changing because in this case I got what I needed out of the analysis.

So I think that's probably a good place to stop. I kind of showed you a few ways I can make this code more production-ready by adding in more errors so that when something goes wrong, I get notified about the script. I also spent a little bit of time yesterday figuring out how I could get rid of this dependency on the notify package to make my code even simpler, which I should put in there because it's kind of nice. And that just means I'm no longer using the notify package, but I'm using the HTTP package to do this directly.

No real reason to do that except that I think if you were doing this and putting this code in production in a real company, it gets pretty hard to use code from random GitHub repos because that code could change at any point and many IT departments will not let you just use random code from the internet. So I think let's stop there and we've got some time for questions.

I will not tell you about some of the challenges of not just my computer, but you did see a few of those along the way. And I will tell you the thing that is hardest to debug is when this doesn't work, right? Because when this doesn't work, all that happens is you don't get a message, which is obviously very difficult to detect.

So I think any of these problems, you should expect some pain and frustration, especially when you do it the first time. I think one of the advantages to using tools, commercial tools like Posit Connect, is that they actually help you figure out when something didn't run and didn't do something, which is the hardest case to figure out. So let's stop there and take questions from Slack. Federico, do you want to ask them or do you want me to just pick them out and read them?

I would just unmute all so if they want to ask you directly a question they can. There's something in the chat already. Iris, would you like to read the question, ask the question yourself?

Yes, I can read. I have two questions. The first one is about this web scraping. Apart from RSelenium package, are there any other R packages which can scrape JavaScript-managed web pages?

And the second question is about this data drift. How to automatically identify such drift? Thank you.

So these are my answers. First, rvest now has experimental tools for scraping live pages that run JavaScript. So this actually runs a web browser in the background and interacts with it. So you can interact with any website exactly as if you're a real person.

To echo one of the questions earlier in the chat, I will not be telling you how you can do this to scrape Ticketmaster or other places like that. I will say these techniques generally don't work on any website where you can imagine people really care about scraping, because Ticketmaster, et cetera, just wants to stop people from scraping it because they don't want to enable scalpers. So they introduce a bunch of tools to stop that, which of course you can overcome if you're creative enough. But I would never suggest such a thing.

Identifying data drift, I think, is more challenging. I'm kind of surprised there's not more research and interest in this. I think the best thing I've come up with, or suggested to me, was this applicable package that Max Kuhn suggested. And basically what the applicable package does is every time you make a prediction, it tells you how far away from the training data is that prediction.

And so I think that just seems like something you probably want with every prediction, right? Am I making a prediction that's solidly in the body of data that I've seen before and I can feel very confident, or am I making a prediction that's a very long way away from the data that I used to fit the model, in which case I should, you know, I should take it with a grain of salt? Or maybe if it's even far enough away, I should automatically flag that and encourage people to refit the model.

You know, and there's a similar vein from my colleagues Julia and Isabelle to help you set up this regular cycle of model assessment and monitoring so that when your model does drift away from reality, you've got some chance of catching that.

Isabelle, would you like to ask the question directly? Maybe? So she said, “I've used the package that notifies you in Slack and that worked great.” Maybe you want to say something.

It was not really a question. It was just that there was an alternative to use for the notifications instead of the notify.

Yeah, there's a ton of packages out there. I think slackr is useful.

One of the things that I like about notify is there's just so little there, but it's free, and you don't have to worry about one of the other things that's painful about putting stuff in production: how do you get all of your credentials shared correctly?

And so if I was going to publish to Slack, I need to somehow get either my Slack username and password, which would probably be a bad idea to put on my GitHub, or some kind of token that Slack could give me, and it's just a bunch more work. But I think if you're doing this inside your organization, tools like this are really useful.

Yeah, I was running it from my computer. The only step that was not automated was when the code was run. That step was still manual. It depended on when the data was generated. It was sequencing data, so I was waiting for the sequencer to finish.

But then the good thing is that the lab would get notifications, and especially it was about the results. If some of the data was out of the threshold that we were expecting, the lab would know that there was probably an error in sequencing and they could fix it.

And I put everything in GitHub except the credentials. That part was ignored. So the file with that was ignored, so I didn't have that problem.

Yeah, another package that, if you're just doing that kind of long-running thing locally, is beepr, which will make your computer play some music. That's super low stakes, but I think that idea of notifying not just you but potentially a channel on Slack is a really powerful idea.

Even I was adding plots so they could see the results. That was the problem, so they could really see, hey, this plot makes no sense. Probably we have an error because there was an input of data that was manual, that was created by the lab technicians, and if they would make an error when they were preparing that file, the data made no sense. So I needed to tell them as soon as possible, your data makes no sense. Fix the file.

Yeah, makes sense. And David asked a question about how you manage credentials in production. There's two ways, I think. There's the way that's not particularly secure. It's okay. It's fine. That works everywhere, and that is to use environment variables.

And so locally what that means is you could run a script like `edit_r_environ()`, which I'm not going to run because that would show you all my environment variables, which contain a bunch of secret stuff. The basic idea is you have this one file, like your `.Renviron` file, which contains a bunch of things that never gets committed to GitHub.

And then on GitHub, under Settings and Secrets and Variables, you can add these. Something that confuses me: I think I want a repository secret. So once you've set it, you can never actually see it again, but you can't edit it, you can only replace it. But there are ways you can read that into an environment variable in your GitHub Actions.

So you have to be careful to never print that out, although GitHub does take some basic precautions to make sure you don't accidentally do that. But that allows you to have something that's secret locally and secret anywhere else. So that environment variables thing basically works everywhere, but it's kind of a pain because it typically relies on you doing some kind of copy and paste.

One of the things that we've been trying to work on now in Posit's professional product is making auth kind of just work. So if you're using Databricks or Snowflake, all of the credentials kind of magically flow through. And I think in a well-resourced organization, that's the way it should work. Your administrator should take care of all of this auth stuff so you don't need to worry about it.

Until we get to that point, environment variables, so you do whatever you need to do, wherever you need to do it, basically.

Okay, great. Thank you. There is a question from Eugene. I don't know if you want to ask him, but I shared the question as well. So I wanted to ask myself, what is the future looking like for R?

Yeah, I'll preface any remarks. I think there's this Yogi Berra quote, I think. Like, making predictions is hard. Yeah, it's tough to make predictions, especially about the future. So I don't know. I don't know what's going to happen.

I would say one of the things that make it hard to get a sense for what's up with R is I think the absolute number of R users is still increasing, but the percentage of people using R for data science is decreasing because the number of people using Python for data science is increasing faster.

Don't get me wrong, Python is a great language, and I think the reason more and more people are using it for data science is it's a great general-purpose programming language. But I don't think it's reasonable for there to just be one programming language. I think it makes sense to have some general-purpose tools and more special-purpose tools.

And while R is a general-purpose programming language—you can do anything you want in R—it's definitely particularly well-tailored for the needs of data science. And I think the design of R means, in my biased opinion, that tools like ggplot2 and dplyr are always going to be better in R than in basically any other programming language because no other programming language gives you the flexibility to implement those sort of APIs, which give you this very fluent interface for exploring data. And I still think ggplot2 and dplyr are better than their Python equivalents, and I think they always will be.

Is that enough for R to survive in the long run? I don't know. I hope so. I have no intentions to stop using R. I will continue to do my darndest to make sure that R stays competitive and around in the long run because I love it, and I think it's a really great environment.

It's hard to tell the impact of generative AI on this because in some ways it massively reduces the costs of switching languages, because you can ask it to help you learn to program in languages. And at the same time, the thing that makes it easier for me to keep going is when I started using R, it was like maybe they had 1% of the users today. So I've been using it for a very long time since before it got popular. So maybe if it goes up and then declines a bit, I don't know. Maybe that's okay.

And I kind of hope that—I don't know, my hope is that Posit as a company, we get really good at producing Python tools, and so that when Python data scientists are at a company they say, yeah, we really need to buy Posit products, and then that just automatically supports all the R users as well, because there's always going to be people who love R and Posit and they devote their lives to it.

So my hope would be that it becomes a Trojan horse, that we can make it good enough that Python people demand it and then the R users just get a free ride, which is very much not what happens today.

So I don't know. I'm still, you know, I don't know, it's tough. It's definitely scary, it's definitely worrying, and I think kind of compounded with me personally, Twitter is dead to me personally. That just means it feels like the R community has shrunk massively because I don't have that regular interaction with so many people from around the world.

And so it's just all of these, you know, plus the pandemic, just everything kind of, I don't know, happening at once. Things change, the world changes. I don't know. I think it's probably worthwhile for everyone, like, don't put all your—I'm blanking on the—don't put all your somethings in one something. I'm blanking on the idiom.

But it's useful to be diversified, right? You want to be really strong in some areas, but be always willing to learn. At some point in your career you're going to have to learn another programming language. R is going to go away at some point. Maybe it's in 10 years, maybe it's in 50 years, but I don't imagine it existing for the rest of humanity.

So you just have to accept things change over the course of your career, and that's fine. And I don't know. That's a very long rambly vague answer, but that's the best I've got.

Yeah, thank you.

Maybe sometimes it can be annoying when you get proficient and have some fluency in one language and then you need to—but if you do that, like, you keep looking at other languages while you are using your favorite one, it might be easier. But, you know, it's hard.

Yeah, and I will say, I think one of the things that impresses me most about JJ, my boss who wrote the R IDE and many other things, is that pretty regularly, like every five years, he just throws himself into a new field, potentially a new programming language, and just tackles something that he's never done before. And I think that's an incredible skill.

I wish I had that in some ways, to throw myself into the unknown and to go back to that point where you're like, everything is so hard and so frustrating, and to do that again and again and again. I think that's kind of like a superpower.

Thank you. So there are more questions. Alex?

Yes, hello. Can you hear me?

Yeah.

Yeah, Hadley, first of all, thank you for your great book, *R for Data Science*, and it's really helped me for my career. So thank you so much.

And my question is, for example, if someone works with sentiment analysis and he uses both R libraries and Transformers libraries, what is more reliable and robust for production? Would it be better to use your own code, your own libraries which don't depend on external APIs, or should you experiment with Transformers? So how do you make—

Yeah. I mean, there's always a balance of taking dependencies. The more dependencies you use, the higher the chance of something outside of your control going wrong. But the fewer dependencies you use, the more work you have to do yourself. And you have to kind of balance that: what's the likelihood of me doing this correctly and performantly versus something going wrong with something else?

I would say, my hope—and if this is not true, I would hope we would fix it—is that reticulate plus renv, which also captures your Python dependencies, should give you a pretty robust experience, at least in terms of everything works today, and if it works today, I want it to keep working tomorrow and the day after forever and ever. It's going to be more challenging to debug when things go wrong because you're crossing multiple language barriers, but I don't think it should cause problems in production.

And ironically, in some ways, reticulate and Keras and similar wrappers make it easier to install things from Python sometimes from R than in Python itself. Because one of the things that we believe in is that installing software shouldn't be a pain, and so there's a lot of effort put into, like, Keras, I'm sure, has an `install_keras()` function, which we do our best to make sure works reliably.

But now it's Keras 3, so it's much, much better.

Yes. There's some issues I had to—I've turned around some installation issues, setting a Python path. Then I changed the machine, so I had to do that again. But Keras 3 has this issue, so that's a nice, very nice Python connection. Okay, thank you very much.

I don't know if you've got time. We have more questions.

Maybe let's—I have a good answer for one of them. So could we do the question from Melissa? Melissa, I don't know if you want to ask that or I can start into an answer.

Hi, yeah, I'll ask the question. Your definition of what's in production I think is a lot broader than what people traditionally think of. So, you know, I have lots of projects in production now based on your definition. And what are your thoughts on meshing that definition with a more traditional one where it's more IT-focused? And I think this friction comes up a lot more often than—

Yeah, let me find you—I have a slide from another talk, which I decided to not create a slide today, but it's very relevant. And I think this distinction is useful to make, that there's R in lowercase-p production and R in uppercase-P production.

And uppercase-P production is often what people are talking about, where something is so mission-critical to your organization that if it stops working, you'll get paid, right? If it stops working at 3:00 a.m. on a Sunday morning, you will get woken up and you'll need to fix it. And most of the time, most data science stuff does not go in that level of production.

And so while I think you can put R in this uppercase-P production, you don't actually want to put your data scientists in uppercase-P production because they don't want to be woken up at 3:00 a.m. in the morning. That's not kind of what they've signed up for as data scientists.

So this lowercase-p production, which is more about, like, it's running regularly, it's running on another machine, that's great. And every organization, if you look hard enough, has Excel running in production, by which I mean there's some critical Excel sheet that is regularly looked at, regularly updated, and if it broke, senior people in your organization would be pissed off. So if you can put Excel in production in that sense, you can certainly put R in production.

And I think a lot of the challenges are around vocabulary, and people in IT and data science use the same words to mean different things. And I think a lot of it is trying to figure out how to have productive conversations about these issues. But yeah, definitely a challenge because people think it has to be this big all-or-nothing production thing.

And Tareef has this really nice analogy, which is, you know, capital-P production is like going out to a restaurant meal where it's been prepared professionally by chefs. And that's great, but that doesn't mean that home cooking isn't great as well, right?

And so your data science dashboard is more like home cooking. It's not like the professionally prepared dashboards running your organization. Maybe it's only looked at once a week by a handful of decision makers, but it's still useful, it's still important. It just doesn't need to get to that same level.

Thank you. We'll take one last question, I think, Federico.

There are two more questions we haven't—what do you think about the R code generated by Gen AI, and can we use the code for production? And then USDA and AAS embraced R within the last five years and other nearly to 100 internal users. It's going to be okay.

So that's not, you know, if any of you would like to answer the last question to Dr. Hadley, please do it. So this is your chance before we end this meeting.

Okay, so I think it's just, what about generative AI? What's going to—you mentioned something, but—

Yeah, again, I don't know. I would say I'd encourage everyone to try it out, whether it's via Copilot or ChatGPT. It feels like it's going to be—I don't know what impact it's going to have, but it feels like the impact is going to be big.

I'm using it in my code. It's kind of interesting that sometimes it's really annoying because it keeps suggesting things that I'm like, that's not right, and then it suggests something else, and then like, that's not right, and then I'm just like, just stop, like, stop, shut up, you're distracting me.

Other times it's really good at writing sort of boilerplatey code in a way that I'm like, is this good? Because instead of copying and pasting, it just sort of splats it all in, and I'm like, well, if I had to write that by hand, I'd probably rethink it a little bit more, but it's already written, so I'll just keep it. Yeah, I don't know, it's really interesting.

I've spent a lot of time writing R code, and so I can read the R code and pretty quickly assess, is this good or not, or is this likely to do the right thing? Although sometimes even that—it tricks me because it gives the name of a function or the name of the argument that just seems so perfectly suited for what I wanted to do. I'm like, how did I know that that doesn't exist? And then I run it, and the reason I didn't know about it is because it doesn't exist.

So I don't quite know. I find it really useful. I don't quite know how it works if you're not as familiar with R code. Like, how do you assess the quality of it? How do you know if it's doing what you want it to do?

But I think overall, it seems like a big win. It lets you kind of rapidly explore things. I use it a bunch when I'm working in programming languages that I'm not that familiar with or don't use every day. It allows you to get something on the page and then iterate, which I think is incredibly powerful.

So I think my main encouragement is just, like, you know, try it out and see how it works for you.

Yeah, big changes. So, okay, I think time is up. Thank you very much. Thanks for your time and to be here accepting our invitation. You were so kind, and everything went so well.

Yeah, thanks so much for having me. Have a good day, good evening, everyone. Bye.

Thank you so much. Bye-bye.

Thank you. Bye.

Bye-bye.

Bye.

Hi.

Thanks.

Thank you.

Thank you, Silvana.

Ciao, Federica.

Ciao. Thanks so much. The recording might go to my cloud. If it does, I'll share it with you, Federica.

Oh, good, that's great.

Yeah, I have two parts, so I just restarted this one, so it's still recording, so I should stop it.
