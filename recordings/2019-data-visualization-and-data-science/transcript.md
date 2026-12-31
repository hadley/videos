# Data visualization and data science

Thank you. So today I wanted to talk a little bit about how I think about data visualization, which at the end of the day actually comes down to a lot of thinking about data. So I wanted to start with a little disclaimer, which is the last time I really did any kind of biology visualization was the first R package I ever created in 2004. So this is basically the first and last time I ever did visualization of biology data.

Here, this is a project for my master’s trying to create tools to help people diagnose problems with their microarray data. And so here, this microarray has a major problem in this region. And that led to these visualizations I created using the lattice package in R.

How many people have heard of lattice before? Okay, this is a really important package because one of the things that it really facilitated is these lattices where you could easily draw repeated visualizations of different subsets of your data, often called small multiples, which is a really, really powerful technique. But as I worked on this package, I discovered a bunch of frustrations with this code.

And at a similar time, I started reading this book called *The Grammar of Graphics* by Lee Wilkinson, which I found really, really appealing because it described graphics not as these big things like this is a pie chart or this is a scatter plot or this is a hierarchical clustering visualization, but as components. And the idea of the grammar of graphics is you can break down any visualization into these little pieces. And by combining those pieces in different ways, you can create different visualizations.

But the thing that frustrated me about the grammar of graphics was that I was like, this book is amazing. This theory is fantastic. I want to go and try it out. And I did some googling and I found there was one piece of software that was implemented that used these ideas and it cost like $100,000.

So that was a little frustrating. And so that led me to create these open source R packages to make accessing the grammar of graphics much, much easier. So that’s ggplot, the short-lived ggplot, and then ggplot2, so the GG standing for grammar of graphics.

But as I created more and more visualizations, I found that often one of the things that I struggled with most was not creating the visualization so much as getting the data in the right format. So this led to some similar work with reshaping data and trying to get the data from whatever, often frankly insane, format that your collaborator has stored it in into something that you can actually work with.

And then as I worked on that, I discovered, well, often the data that you get is sort of aggregated at the wrong level. And often creating the right visualization is actually a matter of aggregating the data or manipulating the data in the right way to tell that story.

So while today the sort of overarching theme is visualization, I also want to spend a little bit of time talking about these threads as well, the sort of thread of tidy data and reshaping data and a little bit about data manipulation as well, because I think often by reframing a visualization problem as a problem of data organization or data aggregation, it admits a simpler and often more general solution.

And so to this end, each of these pathways now have a package. And now every package basically has to have a logo so you can have a sticker and you can put that sticker on your laptop and then other people can recognize you in coffee shops and you can make new friends based on what R packages you’re using.

And the overarching organization of these packages is now the tidyverse. So the tidyverse is a relatively recent innovation that postdates all of these packages. But the idea of the tidyverse is to say, well, let’s not just think about these individual packages that you need to solve part of the data analysis or data science process, but let’s start to think about how they all fit together and how can we make that a seamless whole whereby learning one package makes it a little bit easier to learn each of the other packages because there are many shared conventions and ideas, deep ideas beneath them all.

And so I’ll come back to this at the end, but basically my work is creating R packages to support the tidyverse and to support this kind of model of data science or data analysis based on this kind of breakdown, which I’m not going to talk about too much today, but I do want to talk about how visualization fits into these transformation and tidying pieces.

And so to make that concrete, what I thought I’d do is just talk about what do I mean by a visualization, because one thing that struck me when I was looking at the posters for VIZBI is when I think about a visualization, I think about something that’s completely different to pretty much all of the posters here. And so I think it’s useful to just talk a little bit about, when I’m thinking about visualizations or when I say visualization, what do I actually mean? What is the domain, the kind of constrained domain, the small part of visualization that I’m actually interested in?

And so to that end, I’m going to give you a little challenge. So here is a visualization. This is a visualization made famous by Hans Rosling. How many of you have seen this before?

Okay, awesome. If you have not, I highly recommend googling Hans Rosling. He does a fantastic job of presenting this data of basically how has the world evolved over time in terms of income and life expectancy.

But I’m going to give you all a little challenge. And what I want you to do is turn to your neighbor and look at this plot and I want you to think about, if you were going to create this plot, what data would you want? I want you to picture in your head what is the dataset that you would use to create this visualization. And I’m going to give you one minute to do that starting now.

Okay, time’s up. So hopefully you all have very strong opinions about how this data should be recorded. And so when you think about this in your head, what’s something that you imagine in one of the columns of this dataset? So hopefully you are all imagining a rectangular dataset. What is something that might be found in one of the columns?

We’ve got the country name, right? That’s identifying each of these dots. And so you might expect that each row in this dataset gives us some information about each country. We also have the world region, right, which is not quite the continents, but something kind of loosely grouped that gives us the colors in the plot.

What else? We’ve got the income on the x-axis and the life expectancy on the y-axis. And there’s two more variables here. We’ve got the population, right, which I didn’t tell you about, but you might have guessed based on this is the size of the dots. We’ve got China and India. Not sure which is which here, but the two biggest countries.

One more variable. The year, right, which we don’t see directly. We’re just seeing a slice of this data. So what we’ll work our way through is this is actually an animation, right? We’re seeing one slice of the data in each frame. And so when you watch this over time, you see the different years ticking by.

So hopefully when you picture that data in your head, you picture something like this, right? We’ve got the country, we’ve got the region it belongs to, the year, the income, the life expectancy, and the population. And this form of data I call tidy data.

So tidy data is not clean data. It’s just data that is in a form that is amenable to analysis. The basic idea of tidy data is very, very similar to Codd’s third normal form if you’re familiar with the database terminology.

The idea of tidy data is to have a consistent way of mapping the semantics of the data, the observations and the variables, to the structure of the data, the rows and the columns. And so in tidy data, each column is a variable, each variable is a column, and then when you do that, you naturally find that each row becomes an observation.

Now it turns out it’s surprisingly difficult to precisely define what an observation is or what a variable is, but by and large, when you’re looking at a concrete dataset in front of you, you can identify for your data what’s a variable, what’s an observation. And if you spend a little time upfront organizing your data into this form, regardless of what tool you’re using to analyze your data, I think you’ll find the rest of the analysis will go a little bit more smoothly because you’ve got this consistent form.

Now of course the original data did not come in that form. It came in a collection of CSV files that looked like this, right?

So this is one CSV file, and I forgot to write down what this is, but I think this is obviously not life expectancy or population, so it must be that income, that GDP. So you can see here this data is not tidy, right? Because this column is a variable, but we have two other variables here, one which is year, which has been spread across the column headers, and the other is the income, which occupies the cell.

So we've got three variables here, and those three variables are stored in three different ways. One is stored in a column, one is stored in the column headers, and one is stored in the values of those cells. And so you can imagine that having three different ways to record the same thing, a variable, is going to make analyzing data like this much, much harder.

And so I really believe the first step whenever you're dealing with a dataset is to take it, to tidy it up, to put it in this regular form, because it will make the rest of your life much, much easier.

Now imagine you've done that and we're going to try and recreate this dataset. Well, the first thing we need to do is just pull out the year 2015 because whenever you're trying to create a complex visualization, a really good way to start is to simplify the problem and try and create a simpler visualization. So here I'm going to create this just for a single year's worth of data like I showed you, and then we're going to try and generalize that to look at every single year.

And now I'm going to do this using code, and I'll come back and talk a little bit later about why I think that's so important. How many of you have used R before? So even if you've used R before, if you've learned R like 10 years ago, this might look a little mystifying because it uses a few weird things.

But I think the thing that's neat about this is you can learn to read code like this even if you've never read any code before just by learning how to pronounce it in your head. And so I think thinking about the phonics of code is really, really important. Particularly when you're learning how to code, learning how to read this aloud in your head is really, really important.

So how do we do that? Well, first of all, we're going to take the gapminder data and then this weird-looking symbol, which is called the pipe. The easiest way to pronounce this in your head is as “then.” So take the gapminder data, then filter it.

This weird-looking thing, this is the reverse assignment operator in R. How many of those of you who have used R have ever used this weird backwards assignment arrow? So until, like, I don't know, 2015, I believed that this was a horror that one should never inflict upon the world. But I've become convinced that it is actually useful because it leads to this really natural pronunciation, and you can pronounce this as “creates.” So take the gapminder data, then filter it, creating a new variable called `gapminder15`.

So we can take this code and read it aloud as a sentence. And I think the ability to do this makes learning how to code much, much easier. So while everything I do is provided in kind of a programmatic interface, my belief is that that is not a huge limitation because I think just about anyone can learn to code at this level. You're not becoming an expert programmer. You just need to be able to translate some kind of simple syntax, simple sentences back and forth in your head between English or whatever your native language is and R code.

So now that we've got that dataset, let's turn that into a visualization using ggplot2. So again, we're going to start with the dataset. The data is always primary in a visualization, or when I think of a visualization, I'm always thinking about the data first. We're going to take the data, then we're going to visualize it using ggplot.

And the key thing in a visualization—this is one of the big ideas in the grammar of graphics, which kind of reflects the work of Jacques Bertin beforehand—is a mapping between the variables in your dataset and the things that you can perceive. And so for short, we call this `aes`, that's short for aesthetic mapping. And by convention, the thing on the x-axis comes first. So we're saying map the x-position of this plot to income and map the y-position of this plot to the life expectancy.

And so that gives us this visualization, which, as you'll notice, is not terribly useful because there's no data on it. So you can see kind of the range of these variables, but we haven't told ggplot2 how we want to display each observation. And so what we need to do next is we need to tell ggplot2 how to represent each row.

And here we're going to say we're going to do that using geom. Geom is short for geometric object. So each row is going to become a point, giving us a scatter plot.

So this is sort of one of the big differences between the grammar of graphics and other graphics systems: you don't say, “I'm going to make a scatter plot,” right? We don't really name this type of plot. We say this is a plot where we've mapped each observation, visualizing each observation using a point geom.

But if we look at this plot now and kind of compare it back to the original, I mean, obviously I haven't done the colors or the sizes yet, but what else is different? It looks here we've got this kind of curved pattern and here we've got a straight line. And if you kind of look carefully here, that's because this axis increases sort of arithmetically, right, whereas this one increases—what's the word?—multiplicatively, right? So here we've got a log scale. So each of these doubles.

And so what we need to do to make our visualization match the original visualization is control the details of how the x-variable, how the income, is mapped onto the plot. And we're going to do that by saying we want to use a log scale on the x-axis. Then we can add in some other details, right? We want to say the color of the points should be mapped to the region.

And the interesting thing about this is that whenever you map some aesthetic property, something you can perceive like color, to a variable, you also need the inverse mapping so that when you look at this plot, when you're reading it, you can say, “Well, purple, oh, that corresponds to Europe.” And so the legend is basically the inverse mapping. The legend allows you to go from what is on the plot, what you can see, back to the original dataset.

We could then also add on the population, mapping the size of the points to the population. We also get a legend there which is not particularly useful. But this sort of plot is what I think of as an exploratory graphic. So this is a graphic designed for you, the person with the dataset.

Like, you are intimately familiar with this dataset. You don't need a lot of explanation. What you need is the ability to iterate as quickly as possible to get to a good visualization.

I'm a very firm believer that the only way to get a really good visualization is to produce a bunch of not very good visualizations. There is like no other way. Like, I believe this about everything, right? There's no way to write something good without writing a lot of bad things first. There's no way to write good code without writing a bunch of sloppy code first.

The thing that is most important is learning how to iterate quickly so you can do those bad things as quickly as possible, working your way up to something that's really, really good.

But we've got this kind of exploratory graphic and we want to make it a little more polished so that we can share it with other people. So again, I'm going to challenge you: What are some of the differences between my visualization and this polished visualization that's being shown on the web? So again, you've got one minute, turn to your neighbor: What are the differences? What's missing in my visualization compared to that polished visualization?

Okay, time's up. So what's one difference between these two plots? What's one thing I'm missing? We've got this big year in the background, yes, so we don't know what year this is for. What else?

Oh yeah, well, there's a lot of fancy interactive stuff here which I'm not going to attempt to replicate. I want you to focus on things that I actually can do. Yeah.

Yeah, right. So these big populations have relatively small circles, right? It would be nice to make them much bigger, right? Like if you look at China and India, you can see they're relatively much bigger, where there's not that much variation between the smallest and the largest populations here. Yeah.

Yeah, we'll look at these axes. Like, you would never want to show an axis with scientific notation to like any normal person, right?

Like, even I find this unappealing, although through many years of training I now know this is 10,000, 100,000. This is pretty unappealing. So it would be nice to kind of tweak these.

Similarly, the colors: ggplot2 just picks default colors that are evenly spaced around the color wheel. This is kind of a reasonable default. It's not great for people with color blindness because unfortunately with four colors you get a red and a green, which are basically going to be very difficult. Unfortunately, I don't think this color scheme is much better.

Anything else? Yes, we've got thin black outlines around the points. That's another thing which is kind of surprisingly important because it makes it a little bit easier to distinguish the circles. Take one more on the back right.

Yes, that is a really key point and you have ruined a later part of my talk, but that's fine. We'll get there anyway.

The other thing a lot of people complain about with ggplot2 is this gray background because a lot of people have read Tufte and are like, oh my god, the data-ink ratio is so terrible. But I really like the gray backgrounds for two reasons. Well, there's three reasons really, two are serious.

The first is when you've got a gray background, you can draw white grid lines, which I think is really nice because they're kind of minimally perceptible. But having the grid lines is actually really important because it makes comparisons much, much easier. And I think on a pale gray background, colors tend to pop out a little bit more.

And then kind of the third reason, which isn't really a good justification, but I appreciate it, is ggplot2 graphics are instantly recognizable, right? If you haven't tweaked the default theme, you know it's a ggplot2 graphic. Although now there are a few kind of newer visualization systems that are sort of cargo-culting this and copying the colors to make it a little harder.

But if we want to make all those changes, we're going to have to write a bunch more code, right? So there were like four lines of code for an exploratory graphic and then we have to do a lot more work to make a polished expository graphic. And this is absolutely normal, right? Just doing something for yourself is always much easier than trying to communicate it to someone else.

My experience writing code now is you can write a four-line function and you have to write 40 lines of documentation to explain to someone else what's going on. You just have to expect that. Communication is really, really hard, is a really important skill.

But if we do that—and I didn't fix the background because, as I said, I really like it—we get this plot. I've got one last challenge for you, and that's just a subtle problem in this plot. So you've got one minute, talk it over with your neighbor, see if you can spot the problem.

Okay, time's up. So this is always a little nerve-wracking because I live in fear that someone will spot some horrific problem that I have not noticed. But what's the problem with this plot?

Yeah, we've got this massive problem. We've got these very large countries, right? And you can kind of see, peeking out behind this one, is half a dot. So you might wonder, well, what else is behind this big dot?

And so what we really want to do is plot these in order so that the largest countries are in the back and the smallest countries are in the front. And so we can do that. Oops, I need to flick back and forth. You can kind of see there's actually quite a few that were missing before.

Now there are plenty of other ways you could deal with this. I heard someone say transparency. You could also, of course, try transparency. You could make these dots, instead of making them filled with a black border on the outline, you could just make them hollow dots and color the outline instead.

But if you're going to make things solid, you really need to worry about what's going on in the background. And I think even here it starts to get a little hard to compare things even though we've made this correction.

So what I want to talk a little bit about now, now that we've created this plot, I think one of the things that's really powerful about the grammar of graphics and ggplot2 is this idea of orthogonality, that we've made a plot composed of these largely independent pieces and that means we can kind of change some of the pieces.

And so the first thing I'm going to do is I'm going to turn this code into a function. And so all this means is now I can give it any dataset and get that same plot. And so I can apply this in various ways.

I can do something that's not really a good idea. I could just say, give me all the information about New Zealand and plot it. This visualization is not optimized to display one country over time, but still this reveals something kind of interesting, right?

In this dataset we're kind of lucky enough that the trend is fairly steady over time so we can guess that this is the early data and we're sort of following it up later and later. But what's happening here? Do you believe that the life expectancy in New Zealand was absolutely identical for like, I don't know, 20, 30, who knows how many plots are down here?

This suggests that the data isn't really complete. Someone's filled in a bunch of missing values, probably a bunch of missing values, with just saying the life expectancy stayed the same over time. And again, we've got this overplotting problem, which, as I look at it, look how thick this black border is, right? I think that's a hint that there's actually like 10 or 20 or maybe even more points in this one single place and really you'd want to look into that more.

But this is partly because I've just taken a visualization designed to display a single year and used it to display a single country, which is kind of not too surprising, it doesn't do a great job. But we can use this to visualize other years. So I'm just recreating that same code, but now instead of filtering to find 2015, I'm now looking at the year 1900 or the year 1905.

And after you do this a few times, you might think, well, wouldn't it be nice to do all of the years? And then maybe I could string those together into an animation. So I'm going to do that.

And I'm going to do that in just a few lines of R code and then I'm going to explain what's going on and then I'm going to run that code and then show you a few variations. But the basic thing I'm going to do here is I'm going to take that data, I'm just going to filter it, I'm just going to look at every fifth year. So this is just when the remainder when dividing by five is zero. So I'm just looking at every fifth year just to make the animation a little faster to do.

And then I'm going to split it up by year. So in your head you should picture now, instead of one big dataset that has every year, I've now got a bunch of individual datasets. And then I'm going to say for each of those individual datasets, I want you to plot it. And so now I've got a bunch of plots.

And so the basic idea is this `map` function takes a bunch of things and a function that does something to those things and it does that thing to everyone in the inputs. And in this case, we have a bunch of datasets. We have a function that takes a dataset and plots it and now we have a bunch of plots.

And I think this sort of idea, this idea of orthogonality, that we can think about a visualization as a function and now we can combine it with tools that allow us to do the same thing a bunch of times with a function. So I'm just going to demo that kind of briefly and hopefully that noise will go away.

Okay, I think it was these guys. Okay, so just to kind of assure you there's nothing behind the curtain, I'm going to run some code. Here is that function I made earlier that just takes a data frame and creates a plot from it. I'm not going to explain that.

I'm now going to split this data frame up into pieces and I can now kind of look at a single piece. This is the first piece. So you can see this has data for 1800 or I could look at the 10th piece and see this has all the data for 1845.

And now I'm going to say for each piece create a plot. So now in this thing, this plots thing, I have a bunch of plots. If I look at the first one, you can see that's data for the year 1800. Again, if I look at the 10th one, I can see that's the data for 1845.

And now I could say, well, let's save those all out to disk. And while it does that, I'm going to show you this is kind of the poor man's animated GIF, right? So I'm just going to flip through.

But you can see there's a bit of a problem here, right? Why is it difficult to compare from year to year? Because too much is changing, right? Both the data is changing and the scales are changing.

So I'm going to fix that basically just by figuring out the total range over the whole dataset, tweaking my visualization to kind of hardcode those ranges, and then I'm going to do that again, save out all of those plots. And now hopefully you can kind of see the progression over time.

And this overall is a pretty kind of great story because you can see over time basically every country gets better, it gets richer, and the life expectancy increases. Although you can of course see a few exceptions when there are wars and famines and so on.

And then of course I could say, well, I don't actually want a poor man's GIF, I want a real GIF. So I can make an animated GIF, which, I don't know, not really that useful, but they are cool and they're very tweetable. And if you want to kind of promote your work in a way that kind of gets people excited, I think an animated GIF is actually like a legitimately cool way to do that. And here I now have this animated GIF.

But there's other ways I could look at this same visualization because I think of animations as kind of like we're splitting things up over time, we're displaying the years in sequence over time. What if we did that in space instead? And so ggplot2 calls this idea faceting. We're going to split up the data and we're going to make a small multiple for each year.

So I can take that full dataset, apply that same function, but this time I'm going to say split it up by year, and I need to do a little bit of tweaking because I need to make those dots much smaller now. Otherwise, because I'm putting so many on the same plot, I'm going to have problems.

And that's barely readable, but if I zoom it out, it's still not great, right? The orthogonality doesn't guarantee you making these plots much, much smaller than they were originally. So you're going to want to probably do a bunch more tweaking to make the axes a little more readable, and it just looks like black.

But you can see this sort of idea that this gives you a starting point, right? If you decide that this is an easier way to compare over time, there's this sort of tradeoff, right, that the resolution of each individual year is much, much smaller, so you're kind of losing information there, but you can see them all at once, which makes comparisons between years much, much easier.

And I think to me, like, this is the art of visualization: balancing these tradeoffs for your specific dataset. And when you're looking for a visualization tool, I think one thing that you should look for is the ability to rapidly explore the kind of space of all possible visualizations so you can find something that's particularly well-suited for your dataset.

The other thing we could do is like we could animate this in another way using this package called gganimate. So gganimate is a package, as you might guess from the name, designed for animating ggplot2 graphics. So this is not developed by me, this is developed by Thomas Lin Pedersen. This is something that can take any ggplot2 and animate it over time basically by just defining how the frames are going to transition.

So I can create this animation, then I can render it to disk. It's a little slow because ggplot2 is a little slow, right? Like 2.4 frames per second is not a wonderful rendering speed, but I am just going to talk a little bit while that finishes.

Thomas, who wrote gganimate, recently joined my team, and his kind of mission is to make ggplot2 fast enough that we can actually do this rendering in real time so we can get like 30 frames per second rather than two frames per second, which he's been making pretty good progress on.

So now it's made all the plots, it's going to render them, and this time we get a proper video. And you'll notice the year is a little odd because I've made some mistake I couldn't quickly figure out. It's actually linearly interpolating between the years. So this package, as well as creating the actual frames, tweens between them, and somehow I have managed to misalign it so we're getting somewhere in the middle between two years.

But you can see that same idea, and I think a video is like basically superior to an animated GIF because you can like scroll back and forth and control the timing yourself. So I think this idea that you have these orthogonal components is really powerful because you could take that idea of animation and apply it in other contexts as well.

So I wanted to talk a little bit about this ggseg package, which is again not by me. You can read more about it in this blog post by Dr. Mowinckels. It is kind of bringing it back to biology. It has some brain atlases so that if you are working with neuroimaging data, you can easily visualize different regions of the brain.

And because it just supplies some specially formatted data, you get all of these properties of orthogonality. You can now facet it to compare different data or you can combine it with gganimate to create an animation of the brain changing over time. And I think the thing that's neat about this is that, because again of that orthogonality, you can take these same ideas that you learn in one domain and apply them in many other domains. There's a similar project called gganatogram which does a similar thing for the anatomy of humans and mice and other structures.

So to finish off, I wanted to talk a little bit about why I believe kind of programming is so important because I think the downsides of code are so obvious. Like when you open up RStudio, all you get is this blinking cursor. It doesn't limit you in any way, but it also doesn't give you any suggestions of what to do next.

And this is pretty overwhelming when you first get started, right? Because what do you do next? Everything is like equally easy or, in other words, everything is equally hard. So why should you code?

And I think there's like three main reasons. First of all, code is text, code is able to be read, and it is reproducible. And I think this first reason is because it's just text, you get this really powerful workflow of like copy and paste, right? Not the best programming workflow, but a really powerful workflow that you can start out with and then get better at over time.

And as well as just copying and pasting code to kind of repeat what you're doing with different variations, you can also do things like copy an error message, paste it into Google, go to the Stack Overflow page, copy the answer, and then paste it back into your console. Again, not the best programming technique, but one that is employed by basically every professional programmer in the world and really, really powerful.

Like this idea that code is text makes it so easy to share with other people, whether that's you like emailing your TA to ask for help with your code or them emailing the answer back to you. Like if you don't have code, if you're pointing and clicking, it's much, much harder to explain like how did I get myself into this state and how can you help me get out of it.

Another thing that's really important about code is that you can like look at it after it's been run and other people can read it and kind of critique it. In the rare occasions that I use Excel, this is the dialog that I live in fear of because I've selected this column and then I've sorted it. And Excel gives me a choice. I can either expand the selection, which is basically going to sort every column, or I can keep it as is, which would just sort this single column, basically randomizing my data.

And the thing that's scariest to me is not this dialog and that I might click and do the wrong thing, but once I have done that, there's no way to know that that has happened. Like I cannot easily read the sequence of operations that has gone from my raw data to my final output. And so this idea that you can read code, that you can critique it, I think is really, really important.

And then finally, because code is like rerunnable, it allows you to create work that is much, much more reproducible. Right? If the data changes, you don't have to carefully and painstakingly remember the sequence of actions that you took last time. You can just change the data and rerun the code.

And that is particularly powerful in conjunction with tools like R Markdown, which allow you to mingle prose and code together. So what R Markdown does: you write prose and code in one file, it runs all of the code and inserts the results of that code into your output, and then you can decide how do I want to render that, typically as an HTML file, but also as a Word document or a PowerPoint document or something else.

And so I just want to show you a very simple example of that. So here I have prepared a report for you about this data. So you can see I've got some code here where I read the data in, I have a very important finding, which I did not explain.

And what I can do is I can render this document or knit this document and run that code and insert the results directly into the document. Right, there's no more creating the plot, saving it, and then copying and pasting it into your Word document, and then forgetting to update one figure and having an inconsistent paper. You can now re-render the whole document as the data changes.

And not only can you produce nice HTML documents for sharing on the web, but you can also create PDFs or Word documents. Word takes longer to open on my computer because I rarely use it. Or PowerPoint presentations. Or if you're so inclined, even Beamer presentations.

Do people use Beamer here? Who's a Beamer user? Okay. People know what Beamer is?

You always know when someone's giving a Beamer presentation because it gives you, on every single slide basically, the name of the talk, the name of the person presenting it, and the slide counter. And it's almost always a 15-minute talk, and the slide counter, you can see you're at minute 10 and you're at slide 15 of 230. That was just a jab at Beamer users, but you can create very nice presentations.

So R Markdown is part of this broad ecosystem. It's made up of these two packages, R Markdown and knitr, but there are a bunch of other tools that work with it for creating reproducible examples. You can write entire books using R Markdown. This is basically the only way I write now. And you can also create package websites using very similar technology.

So to kind of sum up, to me, I think about visualizations very much as this mapping from data to things that you can see, and I strongly believe that the right way to do that is to express those ideas using code. And I'm very much motivated by this quote by John Chambers, the author of S, which is the precursor of R, which is from the early '80s, that the motivation is that I want you to kind of begin in this interactive environment. You are programming, but you don't have to think of yourself as programming. Like, I want to trick you into programming, basically.

So you can start out with these sort of simple recipes, by thinking about the phonics, thinking about how to pronounce code, but over time, if you need to, you can kind of slide deeper and deeper into the world of programming, but only if you want to. I'm not going to force you, but I personally find it really cool, and I want you to learn more, but I don't want you to do it against your will.

And the thing I think about a lot is this idea of a pit of success. So a pit of success is very different from a pinnacle of success, right? Because to get to a pinnacle of success, you have to work really hard. You have to climb the mountain. I want to create a pit of success that you kind of fall into by accident.

What I'm thinking about is, how can we as much as possible make the path of least resistance a path that's going to lead you towards successful outcomes? Now I don't want to oversell my work to date. I think we've kind of generated a pothole of success that you kind of trip a little bit into, but this is what motivates my thinking.

How can we dig this pit that you fall into so that you can naturally express your ideas in code in a way that you spend your precious cognitive resources thinking about the visualization challenge, thinking about the data analysis challenge, and in the ideal world, your fingers just kind of type code without you having to consciously think about it? It takes a long time to get to that point, but that's my goal: where you think about the visualization and your fingers just type the code.

So just to kind of sum up, if you want to learn more about the tidyverse, about the sort of ideas that underlie it, there's a tidyverse website, but this book by Garrett Grolemund and myself is kind of our attempt to explain how you combine all of these ideas to actually do data science. It starts with visualization. I am a huge believer that the best way to teach programming, bar none, is to start with visualization because you get this immediate payoff that helps you through all of the other pain of learning to program.

Thank you.
