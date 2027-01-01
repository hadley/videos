# Creating visualisations with R and ggplot2

Today I'm going to talk about how I think you should be going about building visualizations, building data graphics. I'm going to start off a little bit unusually with my conclusion. I think you should be using R and my package ggplot2. But rather than giving you my opinion, I'm hopefully going to justify these choices to you by answering these three questions.

Why should you use a programming language and not a GUI like Excel or a point-and-click statistics tool like SPSS or Stata? Then, given that you're going to use a programming language, why should you use R? What are the advantages and some of the disadvantages of using R? And finally, why should you use ggplot2, which is my plotting package, instead of some of the others available?

![The slide lists three questions—why use a programming language, R, and ggplot2—followed by two case studies.](images/00051.jpg)

Talk outline

Then once I've got done telling you why you should use R and ggplot2, I've got a couple of case studies which will hopefully show you how effective R and ggplot2 can be.

## Why use a programming language?

Why use a programming language? I think there are four main advantages and one possible disadvantage. First of all, a big advantage of using a programming language is reproducibility. Once you've written the programming script, you can see exactly what is done at every single step. You have a great concept of provenance, that you can follow the data from every step, from its input to its eventual output in a report.

![A composite photograph shows the same woman at several stages of baking, from mixing ingredients to taking cupcakes out of the oven and tasting one.](images/00096.jpg)

Reproducibility

How many of you use Excel in the audience? One example I like to give of Excel: it's a real common problem. How many of you have gone to sort a table in Excel and accidentally sorted a single column?

It's a mistake that's very easy to make, and if you don't catch it immediately, any analysis from then on in is going to be total rubbish. The advantage of using a programming language is that every step is laid out clearly. You start with the original data. You never modify it manually. You always write commands to modify that data, so you can see exactly what's going on.

The converse of reproducibility is automation. Reproducibility is about recreating the past in the present. Automation is about planning for the future in the present.

![A toy robot appears beside the word “Automation,” introducing planning for future data updates.](images/00169.jpg)

Automation slide

If your experience is anything like mine, when you're given a dataset, you'll be told, “Here it is, here's the final dataset. You can go ahead and work with this.” Then a week later, they'll come back to you and say, “Oh, sorry, we made a mistake here. We ran the wrong database extract, and we're missing a few records, so here's a new update.”

Or maybe your data is updating as planned, a new year's worth of data is coming in, you've got a new survey from another country. You don't want to have to laboriously repeat every single step you did on the previous analysis. You want to be able to run through and redo everything that you've done already.

Typically, automating an analysis takes a little bit more time up front. You've got to plan for a few more contingencies than you would otherwise, but in the long run, it's going to pay off in terms of saving time because when a new dataset comes in, you can rerun a script and reproduce exactly all the steps you ran on the previous example.

![A slide titled “Just text” shows an R script that loads and subsets data, merges it with geographic data, and creates maps.](images/00238.jpg)

Code shown as text.

Another big advantage of a programming language is that it's just text. It's easy to deal with. For example, if you're having a problem with it and you want to send the problem you're having, you can copy and paste the code and put it in an email. If you want to track all of the steps that you're making over time, the changes that your data and code are undergoing, you can put it in a revision control system and track exactly how it changes.

If you want to reuse some of your code in another project, you can copy and paste it. Or perhaps if you're really worried about preserving your code for the long term, you can print it out and put it in a book. That's not terribly effective for running the code again, of course, but at least it's very easy to make an archival copy.

That brings me to my next point, which is that the code is also an artifact of communication. Well-written code not only does the job, but it also explains what it's doing. A script file that runs an analysis is an artifact of communication as much as a report because it not only tells the computer what's going on, but it also tells other people what's going on, and just as importantly, it tells future you what's going on.

![A megaphone labeled “Communication” illustrates the idea of code as a way to communicate with other people and one’s future self.](images/00290.jpg)

Communication slide

I don't know how many times I've come back to an analysis a couple of months afterwards and I look at the code and I have absolutely no idea what I was doing at the time. But if I've worked on making the code an artifact of communication, if I've added comments, if I've rewritten it a little bit to make it clear, I can read it through and understand what I was trying to achieve. Coupled with the fact that our code is just text, even if you don't understand the details of R, as long as you're familiar with some programming language, you can typically understand what's going on with R.

## Learning curve

There's one big disadvantage of R, and that's the learning curve. Learning R is frustrating. You are learning a new language.

![A man shouts at a laptop, illustrating the frustration of learning R.](images/00361.jpg)

The learning curve

The advantage of learning a programming language over learning a human language is the syntax and grammar is much simpler. You can learn those in half a day fairly easily. You don't have to worry about conjugating verbs and tenses and genders. It's very simple grammar.

The vocabulary you need is much smaller. I think the working vocabulary is about 300 or 400 words, which sounds like a lot, but it's certainly a lot less than the 2,000 or 3,000 you need to be fluent or at least be able to communicate yourself in a human language.

What's hard about learning a programming language is learning the new abstractions you need to deal with. There are certain concepts that exist in programming languages that don't exist in human languages. It doesn't matter what your native language is, you'll be meeting new abstractions, new ways of thinking that you haven't met before, and mastering those is what's complicated.

![The presenter addresses an audience seated around tables while discussing unfamiliar programming concepts.](images/00405.jpg)

Discussing programming abstractions

Much like a human language, the key to learning R, the key to doing well is immersing yourself in it. If you pick up R for half an hour every two weeks, you're not going to get very good at it. You're always going to struggle with it. R is not that great for casual usage.

But if you're willing to put in the time to immerse yourself, you can draw on these four advantages: the reproducibility, automation, the fact that it is text, and the fact that you can communicate through code. Provided that you are using it regularly, you do master the learning curve fairly quickly.

Hopefully I've persuaded you that using a programming language is a good idea. You get these four advantages and only one minor disadvantage if you're a casual user.

Why should you use R in particular? R is an open-source environment for statistical programming, and I think that that's one of the biggest advantages of R, that it is open source. Of course the fact that you can go in and read the source code for all the internals of R isn't going to be so important most of the time, but it has a lot of corollaries that are important.

The first thing is that R is free. It's free in the sense that you don't have to pay money for it, and it's also free in the sense you're not restricted with what you can do with it. If you don't have a lot of money, using R, it doesn't cost anything.

![A roll of US dollar bills illustrates that R costs nothing to use.](images/00497.jpg)

Freedom

The other thing that's great about R, a consequence of the open-source nature, is it has a fantastic community around it. Some people quote the figure that about two million people are using R worldwide. It has a fantastic community. It has a vibrant help list where if you are having problems, you can email and you're very likely to get a response that helps you out.

![A group of lemurs huddles together, illustrating R’s community of users and contributors.](images/00518.jpg)

Community

The community has also written a lot of add-on packages for R, so there's over 2,000 packages for R which do things like importing datasets from different environments, from SPSS or Stata, as well as all sorts of other exotic formats. Also many people have implemented statistical and machine learning algorithms, and it is used for cutting-edge statistical research.

If you're doing research in statistical computing, the chances are you'll be doing it in R. The advantage of that is if you read an interesting new method in a scientific paper, typically it's very easy to download the R code and then use that.

There is one small disadvantage with the community. It's made up of a lot of academics, and sometimes they can be a little bit prickly.

![A spiny hedgehog illustrates the speaker’s warning that some members of the R community can be prickly.](images/00578.jpg)

Prickly

R-help unfortunately is not the friendliest of mailing lists, and fools are certainly not tolerated gladly. But if you have a thick skin and you're willing to spend a little bit of time to clearly express your problem and to say what you have tried, then R-help can be a fantastic resource. Certainly I've been shot down on R-help and belittled many times, but it hasn't hurt me.

## Runs anywhere

The other neat thing about R is it runs anywhere, so it runs on Windows, on Mac, on Linux. It also runs on all sorts of exotic things like Solaris and IRIX. People have even ported R to run on PlayStations and Xboxes. Pretty much anything that's a computer can run R. You don't need to worry about having the latest and greatest hardware for it to work.

![A person sits high on a traffic-light structure against the sky, illustrating R’s ability to run on many platforms.](images/00620.jpg)

Runs anywhere

Another neat feature of R is that it's build-it-yourself. You get the Lego pieces to build up whatever tools you want. You're not locked into pre-programmed statistical routines like you are in SPSS or SAS. This is both an advantage and a bit of a disadvantage.

![A pile of assorted Lego pieces illustrates R’s building-block approach to creating tools.](images/00644.jpg)

Build it yourself

If you're doing something standard, it's typically easier to do it in SAS or SPSS or Excel because you just have to click a few buttons and it outputs the standard results. However, most of the time you don't want to do something absolutely standard. There's some small variation, and trying to do that variation in SPSS or SAS can be very difficult.

R is neat because of these building blocks. You're not restricted with what you can do with it. If something doesn't exist, you can build it yourself. Again, the community has done that for a very large number of packages, over 2,000 packages, implementing all sorts of things that don't come bundled with base R.

Another disadvantage of R is that compared to other programming languages, R is relatively slow. In practice, this isn't necessarily a big problem because you don't care whether R is slow compared to other programming languages. You care whether R is fast enough for your purposes. For the vast majority of datasets, it is fast enough.

![A turtle appears beside the word “Slow,” illustrating R’s relative speed compared with other programming languages.](images/00710.jpg)

R can be slow

It doesn't matter if it takes two seconds to run a big linear model or it takes half a second. That sort of difference doesn't make a lot of difference in practice. Even if it is slow for the particular problem you're trying to solve, you can take advantage of R's fantastic connectivity.

## Connectivity

The origins of R were a way of combining Fortran scripts and C scripts into a more user-friendly environment, so it interfaces very easily with C and Fortran for high-performance computing. It's just as easy to connect it to Java. It also connects to all of the major database platforms. People have written packages to import just about every data format that you can imagine.

R isn't an island. It isn't designed to exist by itself. It interacts and works with many other things in the real world.

Hopefully that's persuaded you to use R. The big advantages, I think, come because it is an open-source programming environment. It has a really good community around it, and it allows you, because it is a programming language, to take advantage of those four initial environments.

Why use ggplot2? ggplot2 is a package, an add-on package to R that I've written that we can use for visualization. To answer the question, why should we use ggplot2, we've got to go back in time a bit, about 2,000 years, to this statement by Euclid.

Euclid, a famous mathematician, made this statement: “If any number of magnitudes are each the same multiple of the same number of other magnitudes, then the sum is that multiple of the sum.” Can any of you express what kind of simple mathematical concept this statement is describing?

![An illustration of Euclid writing appears beside his lengthy verbal description of a mathematical relationship, attributed to around 300 BC.](images/00832.jpg)

A statement attributed to Euclid

What we're saying, if you're doing something like AB + AC, you can rewrite it like this. You can add B and C together first and then multiply it by A. Because Euclid was working at a time before algebra was invented, before we had this nice language for mathematics, he was stuck using a human language, and he had to express his concepts in a way that now seems very laborious and verbose.

## The grammar of graphics

We're in a very similar situation for statistical graphics. The work that I've built on top of is called the grammar of graphics. The idea is to create a language for describing statistical graphics, for describing visualizations, that provides a framework like algebra did for mathematics. It provides a way and an abstraction that helps us to think about, to reason about, and to communicate graphics.

The grammar works very much like an English grammar or a grammar of any other language. It defines the basic components that make up a sentence, or a plot in this case, and specifies how they can be arranged. It gives us a basic set of components that we can rearrange in any way we want to create whatever plot we want.

The ideas were developed by Leland Wilkinson in his book *The Grammar of Graphics*, which published the first edition in '99 and the second edition in 2005. My work in ggplot2 builds upon this and implements it in a freely available open-source package.

When I read this book for the first time, I thought, wow, this is a really fantastic idea. I want to go out and use it. And then when I looked and found out that I'd have to pay about $100,000 to get a copy of the software that implemented it, I was really disappointed.

This was one of the things that triggered my desire to work in this research area, to figure out how can we make it easier for people to communicate and create graphics.

I'm now going to give you a couple of examples of using the grammar, using some data. This is showing the geographic distribution of ozone. You can see down here I've given you the ggplot2 code to create the plot, and up here is the plot itself.

![A grid of small maps uses grayscale pixels to show ozone levels, with months in columns and years in rows. The ggplot code below uses tiles, facets and a white-to-black fill gradient.](images/00986.jpg)

Ozone maps arranged by month and year.

Within each plot, you can see a little map, maybe. Here is the top half of South America, the bottom half of North America, and it's filled up with little individual pixels, and those pixels are colored according to how much ozone there is in that location. What we've done on top of that is we've split it up into a grid. In the columns we have the month of the year, and in the rows we have different years.

We've got a huge amount of data here, but we can see some patterns. If we look at this, you can see in July and August there doesn't seem to be a lot of difference in the ozone. The levels of ozone seem to be fairly constant across the globe. In January, say, in February, you can see there's much higher concentrations of ozone at the very northernmost aspects here.

![A grid of maps uses darker shading for higher ozone levels. July and August are relatively uniform, while January and February show darker areas in the north. The R code below creates the tiled, faceted plot.](images/01044.jpg)

Ozone levels by month and year

Looking down a column, we can compare months across years, so we can look: are there any months that are unusual? For example, maybe June in 1997 looks a little bit different. Maybe that's not the best one. Maybe this one looks a little bit different.

We can say, do any of these months look different? Is something different going on in this month compared to that same month in other years? We can also look across time. We can see how things differ across the duration of the year. For example, we see in summer there doesn't seem to be as much variation in ozone as there is during winter.

How did we create that plot? We created it using the grammar down here. Even if you don't understand anything about R code, you can still pick out some of the pieces. Here's the data, the dataset we're using. This comes from a data expo, a challenge organized by the American Statistical Association.

We're going to map the x position to longitude, the y position to latitude, and then we're going to make the fill color of each of these little cells proportional to the ozone levels. We're then going to display this. We're going to use a geometric object which is a tile, a little rectangle which tiles the plane. We're going to facet it. We're going to break it up by month and year.

We're going to specify the scale we want: the low values of ozone to be white and the high values of ozone to be black. And then finally we've added on this map component which I've created previously, which adds on this little overlay of the world map so we can see exactly what we're talking about.

A very complicated plot displaying a large amount of data, but we can create it very simply, very succinctly. We just tell R what we want it to display and it takes care of all the details.

Here's another display, exactly the same dataset. Here what we're doing is conditioning on time. Given this month and this year, what is the spatial distribution? What we're doing here is saying, given each location, what are the temporal changes?

![A grid of glyphs represents temporal changes at individual locations. Large, nearly circular shapes appear across the top, while smaller dots and more irregular star shapes appear farther down.](images/01190.jpg)

Ozone variation shown with star glyphs.

How does ozone vary over time? The way we've done that is we've created a little star glyph. What this is is a line plot, but in polar coordinates. You can see a big circle out here means that ozone is high throughout the entire time period. If you look down here, these stars, that means there's a lot of variation between months in the year.

We can use this to pick out, what are some different regions? We can see, look, maybe up here over continental North America, there seems to be one sort of pattern. We can look here, a different-shaped star compared to on the—I forget which ocean this is—versus this ocean, the Pacific and Atlantic, I guess. We can see here there's this spike that many of these locations seem to share. That spike represents a high value of ozone at one particular time point.

We can see many things in this plot that we can't see in this plot, even though they're representing the same data. This is a really important feature of visualizations. One visualization is typically not going to show you everything you need to know about the graphic, but you're going to need to use multiple visualizations. You're going to have to iterate, starting from a simple plot, building up to be more complicated, trying out different things, and the faster you can do that, the more plots you can create, the better you can understand your data.

Having this grammar, being able to think about what is the structure of the graph I want to create, and then writing the R code to create that is really powerful. We can look at the R code for this, a very similar structure. We specify the x position, the y position, the grouping, which is telling us we want a separate little star for each location, and then we want to draw on a polygon. One thing that I'm missing here is that we reuse that map statement again to draw that same outline of the United States. We're telling R what we want. It goes away and figures out how to do it.

![A grid of glyphs appears above code that positions and groups polygons by longitude and latitude, then adds a map layer. The glyphs are larger and rounder at the top and generally smaller and more pointed below.](images/01317.jpg)

R code for the ozone glyph plot.

That's a theoretical justification of using ggplot2. It uses the grammar. Practically, it looks good. It takes care of fiddly details like working out legends, working out nice tick marks on the x- and y-axis.

The advantage of the grammar is that it allows you to create new plots as easily as you reuse old plots. If you come across a new situation where no existing plot works quite right, it's very easy to create a new one. It's not like Excel, where you're trapped into using just the same seven or eight types of plots for every single type of data analysis challenge.

It makes doing the right thing easier. I've tried to make it easy to do the right thing, but if you think you know better than me, if there's some particular situation that I haven't considered, it's still always possible to work around the defaults and do exactly what you want.

Finally, ggplot2 supports a continuum of expertise, so you can start off using it not really knowing much about the grammar, just creating plots. As you understand more about the grammar, the types of plots you can produce become richer and richer, and then eventually you can start to contribute your own components which work with all of the existing components. If you want to create a new type of plot, you don't have to create everything from scratch. You can use many of the existing components. If you want to create a new type of Lego block, you can still keep on using all the same Legos you did before.

## Case study 1

Hopefully I've tried to convince you that using ggplot2, using R, and using a programming language is a good idea. I'm going to conclude by showing you a couple of case studies in which I've used R to do things which I think would be very difficult in other programming languages.

Both of these case studies use data about the US housing crisis. This is a dataset I'm particularly interested in because to me it reflects a problem. The US government is spending trillions of dollars to try and recover from the housing crisis. But how is it spending that money? Is it using the available data sensibly? Is it making silly decisions? Can we see whether the choices that it's making are doing the right thing?

Unfortunately, to see that, we have to spend a lot of time collating the data. There's no central repository where we can get all of the data related to the housing crisis. We've got to piece it together ourselves, and we've got to do a lot of data processing to get it to where we need. As with most things, getting the data is the toughest thing. But once we've got the data, just doing a few plots isn't enough. We need to be able to switch between modeling and visualizing to tease apart some of the many complicated causes.

What I'm going to start with is some data which is about a quarter of a million house sales collected in the Bay Area around San Francisco. We have three variables that we're going to look at: the address that the house was located, the date it was sold, and the amount it sold for. It's hopefully going to illustrate the combination of graphics and modeling which I think makes R really powerful.

![The slide identifies about 250,000 sales and three variables: address, date and sale price. The data will illustrate graphics and modelling in R.](images/01517.jpg)

Bay Area house sales data

I'm going to start off with a plot of the raw data. On the x-axis we've got the date, and on the y-axis we've got the average sale price in millions. Each of these little panels is a different city in the Bay Area. Some of these will hopefully be familiar: San Francisco, Berkeley, where the University of Berkeley is located, and another famous one is Mountain View, which is the home of Google.

![Small plots show average sale price over time for Bay Area cities. The traces are noisy, with a particularly large spike in Berkeley.](images/01552.jpg)

Raw house prices by city

When we look at this, we're trying to see what trends can we see? What's going on over time? Have different cities been affected differently by the housing crisis? We know, for example, cities like Mountain View are very wealthy. Other cities like, say, San Mateo, I think, are commuter hubs. These tend to be filled with people who aren't quite so rich. They have to spend a longer amount of time driving to work.

But when we look at that, can we see any of these trends? What trends can we see? What problems are making it hard to see the trends in this plot? We've got one big problem here that looks like in a couple of weeks there were some really expensive houses sold in Berkeley. This is like $3 million, right? A very expensive house. And there's also a lot of week-to-week variation. We're not really interested in that. We're interested in the long-term trend.

What we're going to do next, instead of looking at the raw data, is we're going to smooth the data. We're going to use one of the many R functions for smoothing data and look at that instead of looking at that raw data. As soon as we do that, we see much more information because those big spikes have been smoothed away and a lot of that week-to-week variation has been smoothed away.

![The same city panels now show smooth curves rather than weekly spikes. Many rise and then fall, while Berkeley and Mountain View rise and level off.](images/01651.jpg)

Smoothed house prices by city

One problem here, though, is there's a lot of variation based on how expensive that area is as a whole. We're not really interested in that. We're interested in how the house prices have changed, not absolutely. It makes a big difference if the average price of a house changes by $100,000 in an area where the house prices are around $200,000 versus an area where the house prices are around a million dollars. We're really interested in the relative change, not the absolute change.

What we're going to do is take these smooth models and we're going to index them. We're going to divide them by the first value so they're all indexed. At the start of this data, around 2004, they all start at one. Now we can see what's gone on with these things relatively. How have the prices changed within a city relative to their starting prices?

If we look at this for a while, it took me quite some time to notice this and a few false starts, but a lot of them followed this increase and then decrease. This is around when the housing crisis started, kicked in. You see Fairfield was about 160% of its starting value, dropped down to less than its starting value. A huge drop.

What we can do with each of these is summarize the curves by recording the height at the peak of the housing boom and then also the change in value at the most recent plummet of the housing crisis. What I'm going to do is take each of these cities. For each of these cities, I'm going to record the increase of value at the height of the peak and the decrease in value during the housing crisis or the most recent value.

![The indexed curve peaks around 2006 at roughly 1.7, then falls to below 1 by 2009. Red points mark the peak and the final low value.](images/01756.jpg)

Peak and plummet marked on Brentwood's price curve.

What I'm going to do is then do a scatter plot of those. On the X-axis, which has been cut off here, is the height at the peak, and the Y-axis is the depth of the plummet. I'll add on city values to those.

![The labeled scatter plot compares each city's peak with its later value. Mountain View and Berkeley are high on the plot, while Fairfield and several overlapping cities sit lower.](images/01799.jpg)

City-level peak and plummet values.

We can see, for example, Mountain View and Berkeley, both very wealthy areas, have done pretty well. In fact, they have both pretty much kept their value. If we go back here to this plot, we can see Berkeley and Mountain View, they don't seem to have been affected by the housing crisis at all.

![Points generally trend downward as peak values rise, though there is considerable scatter. Individual cities are not labeled.](images/01814.jpg)

Scatter plot of housing peak and plummet values.

We're starting to ask some questions. What is it that makes a community particularly vulnerable to this problem? What I noticed here is that this seems to be roughly correlated. There's a pretty strong correlation: if we look at the height of the peak in the housing boom, the higher that is, the more the house prices plummeted in the recent housing crisis.

What I did next is computed that variable. This is the delta, this is the change from the height of the peak to the depth of the plummet. You can see we've got some cities that have increased in value—Berkeley and Mountain View. The housing crisis didn't really happen for them. And some dropped in value by 80%. That's a huge impact.

![The scatter plot shows a strong upward association: cities with lower percentages of graduates generally have larger price declines, while those with higher percentages have smaller declines or gains.](images/01867.jpg)

Housing-price change and college graduates.

And that's on the Y-axis. On the X-axis you can't see this label, but this is the percentage of college graduates in that city. I expected to see some relationship, but this is amazingly strong. As we get more and more educated—in Berkeley and Mountain View, about 60% of them have been to university, versus these other communities where only 20%—there's this incredibly strong relationship with the change in value.

When you look at all sorts of other indicators, if you look at the number of people who live in the house, you see a similar relationship. If you look at the commute time, cities with really large commute times have been particularly worse affected. If you look at cities that have a high percentage of minorities, those are the cities that are worst affected.

The housing crisis has not affected everyone equally. It's affected those people who are already disadvantaged to begin with much more than the people who are very well off.

## Case study 2

That's one case study looking at this housing data. The next one, I want to look at some of the challenges of collecting this data. To create plots like this, we need to be able to combine data from multiple sources. Here I've combined this data that I derived from individual house sales with census data about how many college graduates there are in the city. To be able to do interesting analyses, we have to be able to combine data from many different sources.

![The slide proposes comparing per capita sales of new and existing houses in 25 Texas cities to illustrate data manipulation challenges and the use of R.](images/01976.jpg)

The Texas housing data challenge

I wanted to look at Texas in particular because I could find some data there, and I wanted to compare house sales for new houses versus old houses. And of course in bigger cities there are more people, there are more houses, there are more house sales, so it only makes sense to divide that by the population. This seems like something that should be fairly easy to do, right? You get the number of new houses sold in each month, the number of existing houses sold in each month, and the number of people that are living in that city in each month.

Unfortunately, it's not so easy. This is the sort of plot I want to end up with. Each of these is a city in Texas. We've got some big cities like Austin and Houston should be here somewhere—really big cities. Austin, Houston, and San Antonio are the three biggest cities. We've got other small cities, so Odessa is really small, El Paso, Midland.

![Small time-series plots compare houses sold and built per capita in each city. Most sales lines are relatively smooth, but Midland and Odessa have sharply jagged sales lines.](images/02016.jpg)

House sales and construction across Texas cities

We might expect in the housing crisis, has there been more of an impact on new house sales versus old house sales? We can see some really strange things. Again on the X-axis we've got time, and on the Y-axis we've got the number of houses sold per 100,000 people per month. And we've broken that up into houses being sold and houses being built.

There's some really odd things going on. Look at Laredo, for example, where it seems to be building more houses than it's selling. You might expect to see this maybe for a couple of months, but consistently for eight years to be building more houses than you're selling? Either the property developers in Laredo are crazy or there's something wrong with our data.

It's really difficult to find problems with these datasets when you look at them by themselves. When you combine them with other datasets, you can start to say, well, this really doesn't make sense. Is there something wrong with the data?

To get this data, there are four different data sources. One is the number of houses sold in each city, which comes from multiple listing data, so from when all the real estate agents combine all their things into a single database. That comes from the Real Estate Center at Texas A&M University. We've got information about new construction, which comes from a regular survey conducted by the census. We have population also from the census but collected by a different agency.

The way they're all connected is through this thing called a metropolitan statistical area, which basically corresponds to a city of at least 50,000 people.

When we start off looking at the construction data from the census, we get text files that look like this. Here we've got each city coming down here. We've got the total houses built, the number of houses that are single units, so there's one house versus two houses like a duplex, or five or more, which are apartment complexes which have multiple houses inside them.

Then this is the number of units, so if you build a new apartment complex that has 50 apartments in it, you get a value of 50 here, and this is the number of structures, so there would be one apartment complex.

![The text table separates authorized housing units by building size and counts structures with five or more units. Albany, Georgia, shows 96 units in 12 such structures.](images/02197.jpg)

January 2000 housing construction data by metropolitan area.

There are 224 files like this, one file for each month for multiple years. If we look at another month, this is January 2000 and this is January 2008. Looking back and forth, do they look the same? No.

Unfortunately, because this data has been collected over time, there's been no standardization performed to make sure the data is reported in the same form every time. If you look more closely, you'll discover the files have different headers, they've got different column widths, they've wrapped the long names in different ways, they've put different variables in. Getting this construction data into one dataset over all of the months is very difficult.

![Callouts identify different headers, column widths, name-wrapping conventions, and variables as obstacles to combining monthly files.](images/02237.jpg)

A January 2008 construction data file.

Then another challenge is, once we've got that, how do we combine all these different datasets together? We want to do that by the MSA. In the one dataset Houston is listed as Houston. In the construction data it's listed as Houston-Galveston-Brazoria and Houston-Baytown-Sugar Land and Houston-Sugar Land-Baytown, and in the census population data it's listed as Houston-Sugar Land-Baytown.

In the infinite wisdom, whoever decided to set up these metropolitan statistical areas decided that every year they should go through and adjust them and make sure each name is listed in order of increasing population. The difference between these two is at some point Sugar Land became bigger than Baytown, and so they changed the name of it.

Fortunately for these two they kept the same ID, so these both have the same MSA ID, but in 2003 they decided that they'd redo the whole MSA system, and so before 2003 we have completely different groupings from post-2003. It's basically impossible to compare pre-2003 data to post-2003 data.

Also, this multiple listing service data, even though it says what it has as metropolitan statistical areas, that's definitely not what they are. They're some kind of grouping that it made of big cities in Houston or cities in Houston which are quite different to the true metropolitan statistical areas.

To create this single plot we've got days of work. First, for each dataset, combining all the individual files so we've got one file over time, then figuring out how to link them together and figure out all these differences. I'm not quite sure when that break occurred, but you can see we don't have full data for all of these cities.

![Small-multiple plots show houses sold and built per 10,000 people over time. Several cities have incomplete series, and Midland and Odessa show only sales lines.](images/02373.jpg)

Homes sold and built across Texas cities.

It's really disturbing to me: how are people making rational decisions, how are they figuring out where to spend the trillions of recovery money when it's not even possible to know which cities, for example, have had a big downturn in construction? How can we make rational decisions as a country or as a large organization unless we have all this data, unless we have it collated together, and we're actively trying to make sure it's correct?

I think R is particularly good for this type of pulling together of multiple data sources because it is so flexible, because it is a programming language. As soon as you've figured out some way that all these files have some kind of consistent structure, you can apply it to many of them. If you're going to do this by hand for each of these 224 files, it would take a very long time, and then when new files came along in perhaps a slightly different format, you'd have to keep doing that work.

But once you figure out what the underlying structure is, which of course is not easy in this case, but once you've done that, once you've written a little program, you can redo it again as new data comes in. If I want to update this in a year or two's time, I can redownload all the data, rerun all my scripts, and I have this nice dataset there.

Of course, that doesn't address the problem that there's something very odd going on in many of these datasets, that something is fundamentally wrong with this data collection, which is also worrying because things like the census surveys where they're collecting together.

One thing that's a little bit strange, I think, about America is a lot of these records are kept on a county-by-county basis. There are 3,000 counties in the US, and to combine all this data together in every county, there's no standardization between what software different counties use. To collect all this together, every single county is sending in data to some central location, and then they're doing some minimal processing to create this somewhat crazy data file, but at least they're combining it all together.

They're probably spending millions of dollars collecting this data, but no one's checking to make sure it's correct and they're not making it easy to use. To me it seems like a big waste of money if you collect the data and then make no effort to make sure it's accurate and no effort to make it easy to use for others.

In conclusion, hopefully I've both told you why I think R and ggplot2 are useful for building visualizations, and shown you some particular examples. In particular, a programming language gives you reproducibility, the ability to recreate the past in the present, to have provenance so that you can follow every step of the data from collection to reporting. It gives you the ability to automate future reports when the data changes either in an unplanned or a planned way.

![The slide summarizes programming’s benefits and learning curve, R’s strengths and drawbacks, and ggplot2’s support for describing visualizations and creating plots.](images/02543.jpg)

Conclusions about programming, R, and ggplot2.

It also creates an artifact of communication. You can use it to understand exactly what you did in the future. But of course it has a learning curve. It doesn't support casual use. Much like learning a human language, you need to immerse yourself into it and study it in depth for some amount of time before you master it.

Because R is open source, it gives you this freedom, both that you don't have to pay for it and the freedom to do whatever you want with it. You get a fantastic community who have spent a large amount of time creating packages that you can use to solve your problems. It connects really well to external things, external data sources, external programming languages.

It gives you building blocks. It doesn't give you complete analyses. It gives you Legos that you can combine to build whatever you want. The disadvantage is the community can be a little bit prickly at times. You need to have a little bit of a thick skin when you're using R at first, and relative to other programming languages, it can be slow.

ggplot2 gives you a way to succinctly describe visualization. It gives you a way, once you've figured out what visualization you want, to describe it using the grammar. It takes care of all the details and makes it for you. Thank you.
