# The Role of Visualization in Exploratory Data Analysis

Thanks, Irene. So, I'm going to sort of fortuitously bookend this conference a little bit because I think Mike Bostock's talk was great, but this idea, like, why are we creating visualizations? We're not just creating visualizations to give the pixels on our screen a workout. We're creating visualizations for some purpose. And the purpose that I typically create visualizations for is data analysis.

So, I'm going to talk a little bit about the idea of exploratory data analysis and some of the other pieces you need to do that apart from visualization. And this is a little bit of my journey because I really started off—the first R packages I created were for visualization. But it very quickly became apparent to me that being able to create a good visualization is a result of a lot of successful steps. You've got to be able to get your data into R. You've got to be able to tidy it and arrange it. And unless you can do that, you cannot create a good visualization.

And so, this is my sort of little mental model of data analysis tools or data science tools: the first thing you have to do is you have to import your data from whatever crazy format it currently lives in into your data analysis environment of choice. Now, that for me obviously is R, but I think this applies regardless of what you're using.

Then I think it's a really good idea to store your data in a consistent format. I'm not going to talk about this too much, but I think if you do ever use R, just learning about this idea of tidy data—an incredibly powerful idea, because the idea is you put your data in this one format and you leave it in that format and you're not constantly ramming the output from one function to the input for another function.

Then there's sort of three main tools for actually understanding a data set. You're going to do some sort of transformations. You might be doing very simple things like counting. You might be just changing the order. You might be creating new variables that are functions of existing variables. Like simple stuff, but often very important.

And there are two really big toolkits that are useful. Visualization, which is obviously the focus of this conference, so I'm not going to talk too much about this. But visualization fundamentally is a human activity. This is making the most of your brain.

And this is both a strength and a weakness of visualization. You can see something in a visualization that you did not expect and no computer program could have told you about. But because a human is involved in the loop, visualization fundamentally does not scale.

And so, to me, the complementary tool to visualization is modeling. And I think of modeling very broadly. This is data mining. This is machine learning. This is statistical modeling. But basically, whenever you've made a question sufficiently precise, you can answer it with some numerical summary, summarize it with some algorithm. I think of this as a model.

And models are fundamentally computational tools, which means that they can scale much, much better. As your data gets bigger and bigger and bigger, you can keep up with that by using more sophisticated computation or simply just more computation. But every model makes assumptions about the world, and a model by its very nature cannot question those assumptions. So, that means at some fundamental level, a model cannot surprise you.

So, that's why I think modeling and visualization are so complementary. Visualization can surprise you but doesn't scale. Models don't surprise you, but they scale. So, the vast majority of any real data analysis, any real data science project is going to involve doing these things again and again and again.

And then at some point, which I'm not even going to really touch on today except I'm going to be doing it to you, you have to communicate the results of your analysis. Now, visualization also has a really powerful role to play here as well. It's a great way of getting those insights that are in your head into the heads of other people. But I'm not going to talk about that today.

So, today I want to focus on this explore part of this: this transforming, this visualizing. I'm not really going to do any modeling today, and I don't want to talk about this abstractly. I want to talk about this concretely. So, what I'm going to do is I'm going to show you two examples.

And I was trying to think, like, what data is the most interesting data to show you? And really, personally, I think the most interesting data is data about me. So, I'm going to show you two little data explorations that I've done recently for fun.

The first one, we're going to look at my patterns of GitHub commits. And then we're going to look a little bit at places that I've traveled to. And then finally, we're going to culminate them in this diagram where we look at my GitHub commits based on the time of day and the time zone that I'm currently at and whether or not I'm traveling.

So, I'm going to do this with a live demo. Not only is it a live demo—hopefully, I have enough battery—I am also using the development version of a number of packages and the development version of RStudio, so wish me luck.

So, I'm going to load a bunch of R packages. I'll talk a little bit later about some of these packages so you can at least look them up if you're interested. And I'm going to write a couple of little helpers. This is just going to scrape the data from GitHub using GitHub's API. And I'm not going to live that dangerously, so I have actually cached all this data locally. I am not going to download it live for you.

But what I'm doing basically, I've got to do this to get this data, I've got to do it in two steps. First of all, I have to ask GitHub, what are all of the repos I've contributed to? I've just asked it for what I am reasonably certain is the last 100 repos that I have touched. And then I'm going to go and get all of the commits to all of those repos. Now, this takes a little bit longer, but I've cached it locally and then we can just take a look at this.

So, this is a JSON file, which is basically a hierarchical structure. You can see I've got a whole bunch of repos. If I drill down into a repo, inside that repo, I've got a whole bunch of commits. And then I've got some information about each commit, which is like the SHA, which is the unique identifier.

Then we've got some information about the commit itself, like who committed it? Well, this one is not me. This is Scott. What it was about. And somewhere in here—oh, in here—when that commit occurred.

So, what I'm going to do is I'm going to do a little bit of scripting. That would be helpful, but it is the wrong plug. I think we'll manage. This is going to be like one of those horrifying—anytime anyone ever posts a screenshot of their phone on Twitter, there's always like 2% battery left, but I like to live dangerously.

So, Jenny Bryan has a fantastic name for what I'm going to do next, and that's rectangling. So, I'm going to turn this crazy hierarchical list into a rectangle. A rectangle, which is a tidy rectangle, which means each of my columns is a variable and each of the rows is an observation.

So, I'm going to end up—oops, and I just accidentally pressed the wrong keyboard shortcut, so I am running the entire script. I'm going to end up with this data frame where I've got here about 23,000 commits. I've got the repo, who authored it, the date, the date-time, and so on. And I've done a couple of little tricky things here.

So, originally this data from GitHub has a date-time. So, this is the exact instant in time that that commit occurred. Now, I'm going to partition this into two things, into a date and into a time. And I'm going to do this partitioning thing in a really kind of tricky or perhaps, well, very hacky way.

I'm basically going to say I'm just going to convert all of the years, months, days, and seconds to exactly the same time. So, I'm just going to have basically times on January 1st, 2016. But this idea that I've got this variable, I want to partition it into two pieces, is a really useful idea.

So, done that. The first thing you do whenever you've got some data from somewhere, it's a really good idea to take a look at what's in there. So, I just counted the number of commits in each repo. There are some surprises here. So, for example, the sparklyr repo, I'm like, well, I haven't really done anything on that. I worked on dplyr and a few of these other things.

But that kind of looks okay, but when we look at this, the count of authors, you'll see there's 22,000 commits here and only 4,000 of them from me. So, with this GitHub API, there's no way to get just the data about me. I've had to pull in all this data about other people I couldn't care less about, so I'm going to get rid of those.

I'm going to do a little bit of filtering just to basically look at the last year's worth of data. And then I'm going to arrange it in chronological order and just take a quick look at that again. And again, somehow I've managed to put the wrong keyboard shortcut. Oops.

And let's just take a look at that. So, 3,000 commits now, and you can see you've got the name of the repo, who authored it—that's always going to be me—the SHA, and you can see all of my commits, which are things like “don't need explicit slashes,” I guess. Fortunately, there's no cussing on this page.

The other thing I'm going to do here, which I think is a really great practice when you're doing a data analysis, is I'm just going to dump this out as CSV. And because I am using Git here, I can easily take a look. Wow, that's interesting.

And you can see there is some massive diff there, which is—yeah, thanks—a massive diff, which is suspicious that the data has changed so much since the last time I ran this, which was only a little while ago. But if you're doing a real analysis, you'd be like, hey, what the heck is going on there? But I'm just going to press on and hope everything is okay.

So, one of the reasons I started looking at this data originally was I sort of wanted to try and feel like this is sort of like some self-reflection. Like, what is it that I've actually been working on recently?

So, the first plot I'm going to do is just a plot. Again, if you've never seen R code before, hopefully this is—I guess, how many of you do use R? Okay, cool.

So, even if you've never used R before, hopefully you'll be able to make out kind of what's going on here because the structure of this code is designed to help not only communicate to the computer what's going on, but to communicate to other people. So, here I'm taking this data set, the Hadley data set. This thing is called a pipe. This is basically just going to feed this data set into this step, and it's most easiest to pronounce this as “then.”

So, take the Hadley data, then pipe it into `ggplot`. And here I'm just saying on the x-axis, I want the date, and on the y-axis, I want the repo. And I'm going to display that using a geom—that's short for geometric object—and I'm going to use a quasi-random geom.

So, let's just do a scatter plot first of all, just so you can see why a scatter plot is not very good. Let's do a scatter plot here, run this code, and, well, you can't really see anything, which is part of the point. But you see here with the scatter plot, just because I'm just drawing points, those points ended up plotted on top of each other, and it's hard to see, like, the relative density.

So, what I'm going to do instead is use this quasi-random, and I'll show you on the slide a little bit later if you'd like to learn more about that. But this basically just adds a little bit of random noise. It spreads those points out so they don't overplot so much.

So, that's better. There's still way too many. This is showing you every single repo I've contributed onto in the last year. That's a huge amount of data.

This screen is not very high resolution and it keeps flicking on and off. But I can only fix one of those problems. And so, what I'm going to do is I'm just going to lump together a whole bunch of those repos into an “other” category.

Really. Just going to swap ports in the hope that that will make things slightly better. Okay, fingers crossed.

So, what I'm going to do is I'm going to use this function called `fct_lump` that's basically going to take this categorical variable and it's just going to lump it together so I've only got 15 categories, dumping everything else in an “other” category. It's just a very quick way of simplifying that data. And maybe since this screen is so big—so small—I'll just jump it down to 10.

So, now you can see the 10 repos that I've contributed most to, and the rest are all lumped into this “other” category. Now, this is a step forward because we've kind of got rid of all this small-scale stuff so I can see the big picture.

But how's the y-axis ordered? Well, currently it's just ordered alphabetically, which is, I mean, it's okay, I guess. But I think it would be more useful if I could order it so that the things I've been working on most recently are at the top.

So, I want to improve this visualization, right? But to improve the visualization, I have to modify the underlying data. So, what I'm going to do is I'm going to reorder the repo by the average date.

And then for various not that interesting reasons, that's going to end up with the most recent stuff on the bottom. And certainly, we learned yesterday from Matthew that maybe that makes sense for your culture, but for me that looks weird, so I am then going to reverse it.

So, you can sort of read this pipeline as a series of imperative statements. Take the repo, reorder it according to the average date, then reverse that ordering. Oh, and then don't forget to lump together so you've just got the 15 or the 10 most common repos.

So, now you can see kind of chronologically, I guess, like, yeah, going down through the oldest repos at the top, moving down to the things I've been working on most recently at the bottom. And one thing you can kind of see here, I think, is that I'm pretty bursty, right? You'll see that, like, for a lot of these packages, there's a whole bunch of commits and then nothing happens for a long time.

You might also notice something's going on here. We've got two packages, right, where it seems like I've been working on them exactly the same time. Well, it turns out that if you want to artificially inflate your GitHub commits, it's very easy to do that.

It turns out these are actually the same commits, but this was a project that got split into two pieces and those kind of historical commits ended up in the same place. So, we could weed those out by looking at that unique identifier, that SHA, but I couldn't figure out a simple algorithm for deciding, like, which repo should that belong to, so I just left them in there.

The other thing I'm sort of interested in is, like, introspecting on, like, when do I work? What is my working process like? So, what I'm going to do is I'm going to create a new variable. Oops, no, I'm not.

I am just going to plot those two date-time variables. I'm going to put date on the x-axis as the first argument and then the time of day on the y-axis and again display that with this quasi-random plot. And this is okay, I think, but I'm going to tweak it a little bit.

I'm just going to kind of round each day. Like, there's so many days on the x-axis, it's hard to see the fine-scale detail. So, I'm just going to round it to a week so we're just kind of seeing, like, what do the times that I work on code look like across multiple weeks?

And it looks like you can kind of see—I've made sure this is the right time zone that I'm in—and so you can see normally I don't do much work before 6:00 a.m. and much work after 6:00 p.m., although there are a few exceptions, right? And this certainly was not me getting up at, like, 3:00 in the morning to program.

Well, my speculation is, at this point, without looking at any more details, this is when I was in some other time zone, right? So, it wasn't that my working times had changed or that I'd changed to a place where the times were different. We'll come back to that a little bit later.

Or then we could also say, well, what happens if we look at this by day of week rather than the date or the week itself? And so, you can see I'm not really a hobbyist programmer anymore. I'm like a professional programmer. I just work when I get paid to work, so most of the time I'm working on the regular days of the week.

Now, to create this plot, I've had to do some more data manipulation again, right? I've had to create a new variable from that date-time that gives me the day of the week. And for reasons unknown to me, R has decided that Saturday is the first day of the week, right? And that—well, I guess actually Sunday is the first day of the week, and we're going to go from the bottom up.

So, again, to create a more natural visualization, I have to do a little data manipulation here, which I did have in here previously, but I have accidentally deleted.

So, what I'm going to do is I'm going to take this weekday and I'm going to use this function called `shift`, which just kind of shifts the bottom to the top, and then I'm going to reverse the order of that just to create a more natural, to me, order where the two days in the weekend are next to each other and Monday is at the top of the plot and time proceeds downwards.

So, to create this visualization—this is a really simple visualization, right? This is a scatter plot. Most of the challenges to create this visualization are not in the visualization; it's getting the right data aggregated in the right way, broken down, taking this date-time thing and breaking it down into more variables that are more informative, like the day of the week and the time of the day.

Now, when I look at this, right, we identify most of the time I work between 6:00 a.m. and 6:00 p.m. And at least if you know me as well as I do, you'd imagine that maybe I'm traveling on these times. So, the thing I wanted to look at next was my travel data.

And to be honest, the reason I originally looked at this travel data was laziness, because I've recently decided to become a US citizen, and one of the things that you have to do when you become a US citizen is list all the times that you've left the country for more than three days in the last five years. And I was like, oh my God, that is going to be awful.

But fortunately, I use TripIt to track all of my trips, and I knew TripIt had an API, so I was like, well, why don't I just scrape that, use the API to get that data? And that led to this part of the process, which I abjectly call endless screaming, which was basically trying to figure out how to correctly auth against TripIt's API, which uses some crazy non-standard OAuth thing.

But then I carefully read the web page and discovered that if I emailed them and asked them nicely, they could turn on basic auth, so I can do that. And I'm going to enter my password in a way that you can't see it so you don't hack my TripIt.

And then again, so many modern web APIs use JSON. It's so easy to slurp JSON into R and turn it into a nested tree. I just write a couple of helper functions around that that aren't very important, and then I bring down all of that JSON.

Again, we can look at this just to take a look. So, I've got this JSON file, 177 trips. And if I open one of these trips, you can see some idea. When was this? This is from the 4th of April to the 6th of April, and the primary location was Detroit.

And if I drill down on that, you can see I can even find out the latitude and longitude of that trip. So, I'm just going to go through and I'm going to rectangle that, flattening that list so I have columns like my identifier, the start date, the end date, the latitude, longitude, the city, and the country.

And I've got to run this line. And so, we can look at this, so you can see I didn't rerun this recently enough that you can see this trip. But you can see my last trip was to Detroit, and I travel a lot, obviously.

Again, I want to track what's going on with this data, so I saved that as a CSV. I'm using Git so I can check that under Git, and then if my input data changes, I'm going to see that very easily in the diffs. So, this is just a great way of making sure data is not changing when I do not expect it to change.

Okay, then I thought, well, let's take a look at that data. And so, what I thought would be a great way to visualize it is to put each country I've visited on the y-axis and then basically draw a little line showing how long I was in that country on the x-axis.

And like most initial visualization ideas, this turned out to be basically useless because most of the time I'm visiting somewhere in the US, and most of the time I just visit one other country, and the only other country that I visit most frequently is New Zealand.

The other thing when I looked at this plot that I was suddenly perturbed by is, what country is `NA`? It's like, I don't remember—is that North Africa? But it turns out this is a missing value. So, `NA` is how R records missing values.

And I'm pretty sure this is just some trip where TripIt—actually, I should check that out really before I go on and tell you a compelling story about that data. So, I'm just going to say, give me all the trips where the country is missing. And so, you can see here are four trips where, for whatever reason, TripIt could not tell me where that trip went to. Again, if you're doing a real data analysis, you'd dive into this and figure out why, but I'm just going to ignore it and continue on.

Okay, so I thought then, well, what am I going to do next? So, then maybe it's too hard to show countries on the y-axis. Let's use the y-axis for something more useful. So, I thought I'm going to do the same trick: why don't I put each year as a line and then just have the days within the year?

And I'm going to use my same trick here to kind of find the start day. I'm just going to define that like day of the year, like 1st of January or 5th of February. I'm just going to set the year to 2010 so they all have the same year. And I'm going to repeat that.

Again, this time I'm drawing a segment, right? And a segment has two parameters—well, it's four parameters. It has a starting x position, that's the day my trip started, the ending x position, the day my trip ended. And then I'm going to make these flat lines so that both the starting and the ending y position will be the year.

And when I do this again, I get a little visualization that's a little better, but there's still some problems. And you'll notice there's a couple of years where it looks like I spent the whole year traveling. I was like, that's a little odd.

But it turns out my problem is that this approach is not a very good approach, right? Because if I left on December 1st and came back on February 1st, this is going to end up kind of switching the things around. The line gets drawn in the wrong direction.

So, again, if I was doing a real analysis or something that was high stakes, I'd go back and figure out how to do that correctly. But for now, I'm just going to throw those trips away. And I think that—I mean, you're laughing a little bit, and it's not a great thing in general, but being able to do that, right, just being able to say this is important, but I'm not going to worry about it now, that's a great technique to just ignore it and move on.

So, we'll skip a few steps since I'm going a little slower than I expected. I'm just going to make those segments a little fatter and then I'm going to color them by country. Again, this is not very good because, first of all, I cannot fit like 20 countries on my legend, and then you can't perceive the differences between 20 country colors.

But that's a starting place. This is particularly—that's a terrible visualization because the legend is taking up most of the space. But again, like so many of these challenges are not about the visualization, but about the data. And sometimes the visualization makes me think, well, I need to change this in the data, and then sometimes the data suggests things I want to visualize.

I only have a couple of minutes left, so I'm going to kind of skip to the conclusion. And I will not bore you with the more endless screaming that this entails, but I found an API that goes from a latitude and longitude point and tells you the time zone at that location. And then figuring out how you compute the local time given a date-time and a location is a little tricky.

So, I wanted to show one other visualization quickly here. The other thing that visualizations are great for, and I know Mike is a big believer, is visualizations to check that you've actually programmed something correctly. And the fact that each of these colors, which is a time zone, is on this straight diagonal line indicates that I have coded this correctly, which is awesome.

And then I can skip to this plot where the colors now are a little redundant, so I'm going to get rid of that. And now this is sort of more of an explanatory graphic, more of a communication graphic, so I've added some labels and stuff.

And this is basically my life. When I am not traveling, I am an incredibly consistent GitHub Git committer. I basically commit between 6:00 a.m. and 6:00 p.m. every day. You can see there are two big gaps on Tuesday and Thursday.

I do not take very long lunches on those days. That's when I do yoga. And you can see I hardly ever code on the weekend. But when I'm traveling, well, again, I tend to not code before 5:00 a.m. and I code quite late at night.

Much more variation because all of my daily rituals are now gone.

So, two cool packages if you use R that I wanted to point out, one which I didn't get a chance to show you, but it's called `ggrepel`. This implements some of the force-based layout stuff from D3, so if you want to label a plot, you can make sure your labels are not on top of each other. And this `ggbeeswarm` package, which provides these beeswarm and quasi-random plots, a great way of doing dot plots where the dots don't overlap.

Just want to finish up. I just gave you a very quick overview. Many of you have never seen R code before. Hopefully I have not persuaded you to never see R code again.

If you would like to learn more about any of the things I talked about, many of the packages that I showed today are in what I call the tidyverse. If you'd like to learn more about it, it's got a website, and I have a book about it too with Garrett Grolemund called *R for Data Science* with O'Reilly.

If you want to buy it from O'Reilly, or if indeed you want to buy any book from O'Reilly, you can use this discount code `authd`, which will give you like 50% off the electronic book and 40% off the physical book. Thank you.
