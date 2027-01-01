# My research interests

Good morning, everyone. Sorry I couldn't make it today, but I hope this short presentation will give you a bit of a feel for me and my research. My name's Hadley Wickham. I'm a new assistant professor here at Rice. I graduated from Iowa State last year, and my major professors were Di Cook and Heike Hofmann.

As you might be able to tell from my accent, I'm originally from New Zealand. In this short presentation, I'm going to try and give you a bit of an overview of my research interests and the sorts of things you might learn if you take one of my classes.

## Research interests

In terms of research, I'm interested in developing better tools for manipulating and understanding data. I have a particular focus on statistical graphics and visualization. How can we use the human visual system to help us better understand our data? I'll show you a few examples of that shortly.

![The slide highlights statistical graphics and visualization alongside data preparation, manipulation, and cleaning before modeling.](images/00044.jpg)

Wickham outlines his research interests.

I'm also interested in what happens before we fit any models to the data or draw any plots of our data. How do we take the data that our client gives us or that we've collected and get it into a form that we can load into our analysis package?

Statisticians often say in a real data analysis, you spend 80% of the time on data preparation and only about 20% of the time on analyzing the data. I think this is pretty ironic because in terms of our research focus, probably 99% of statistics research goes on in the analysis, and only a very small amount goes on that bit before the analysis: how we prepare, manipulate, and clean data.

If you haven't gathered it already, my work's very applied. I do a lot of software development in R and produce a lot of R packages that are used by many people all over the world. Here I wanted to show you a couple of graphics, the sort of things that I do in my work.

![Small line charts are arranged by location. Most are nearly flat, while a few show sharp jumps or oscillations.](images/00105.jpg)

Ozone time series plotted on a map of the Americas.

The first plot here is of some meteorological data. You can see we've got North America up here, South America down here, and we've got all these little lines. Each of these little lines is a time series of ozone concentrations, monthly averages over about six years.

You can see for most of the locations on this plot, ozone is basically constant. However, there are a few locations where something really weird is going on. We've got some really big jumps and some locations where the values oscillate very highly. When we look at these values in more detail, it's implausible that the ozone is changing this much, and it seems we have some kind of data quality problem.

This is something really important to know about before we try and model this ozone data. If we were to fit some nice, temporally and spatially smooth model to this data, we're going to get nonsense out of it because clearly the data is not smooth in time or in space. I think this graphic is really neat because it very succinctly summarizes a very large number of data points. We've got 42,000 data points in this plot, and yet we can very quickly see what's going on.

Here's another completely different dataset. This dataset was driven by my own interest in fuel economy, and I've been trying to answer the question: Has fuel economy of cars sold in America increased or decreased over the last 20 years? This is an interesting challenge because the data is there, but it's pretty hard to manipulate. Once we've got the data, creating a plot like this is maybe half a minute's work.

Here we've got it, and for each year, we've got a little histogram of the number of gallons per 100 miles. This is a little bit different to what you normally talk about. We normally talk about miles per gallon, but for various reasons, and if you explore the data a little bit, it's pretty obvious that this is a better measure.

What we're hoping for is that as time goes by, cars get more efficient and these histograms shift to the left, so cars that use fewer gallons per 100 miles. If we look at these histograms, there's not much obvious going on, and if anything, maybe cars are getting less efficient as time goes by.

What's really interesting about this data is that to get to this point is very difficult. The EPA, like most US government agencies, makes all their data freely available, but they make it available in a form that's very hard to analyze. Each year they produce a file which summarizes all the results for all the cars they tested that year, but the formats for every year are different.

![Small histograms plot density against gallons per hundred miles from 1978 to 2007. The distributions do not show an obvious shift to lower consumption over time; the speaker’s video obscures some panels.](images/00267.jpg)

Fuel consumption histograms by year

They started off with tab-delimited, then they changed to fixed-width, then they changed to comma-separated files. They have different fields, some of the fields have different units over time, and it takes a very long time to get the data into a form that we can understand and analyze. I'm interested in the problem of how can we develop better tools to make this process easier because this is something that crops up an awful lot in real life.

![The slide asks how to turn an imagined plot into a graphic and which plots to create. It also highlights the need for tools to understand and critique complex models.](images/00306.jpg)

Research questions in graphics and modeling

For graphics, I'm interested in how you can get a plot out of your head onto the screen. Once you've imagined a plot, you're familiar with the data, you know what you want to plot, how can you describe that plot and tell the computer to create it for you? And then once we've got that, more importantly, what plots should we create? Given a data analysis, given a dataset, what are the plots that we should create so that we can fully understand the data?

I'm also interested in applying these tools to models. As the complexity of data grows, the complexity of our models grows also. As models get more and more complex, we need more and more sophisticated tools to understand what our models are telling us and to give us some ability to understand, to critique, to see where the models are doing well, to see where they're doing poorly. I'm also interested in, as well as data visualization, model visualization and exploratory model analysis.

## Teaching statistical computing and graphics

Currently I'm teaching STAT 405, which is an introduction to statistical computing and graphics. This is a total immersion course in R. You'll do lots and lots of R programming, you'll produce a lot of graphics, and do a lot of data analysis.

![The statistical computing and graphics course emphasizes R, graphics, large data and communication. Past projects include blackjack simulations and analysis of baseball player performance over 100 years.](images/00379.jpg)

Teaching STAT 405

What might be a little bit different to other statistics courses that you've taken is that I focus a lot on large data, from tens of thousands of observations to even up to hundreds of millions of observations. We talk about tools and techniques for dealing with such very large data. How do you think about it, how do you approach an analysis when you've got 100 million observations, and then what are the computational tools you need to bring to the table?

I'm also interested in helping you to better communicate your results. There's no point in doing statistics unless you can tell people what you've figured out. How can you communicate your results through graphics, through text, and also how can you communicate the process behind those results? How can you better write your code so that people can understand what you've done and so that even you can understand what you've done when you come back to it in a couple of years' time?

To give you a bit of a flavor for what we've done in previous projects, last semester we explored card counting strategies for blackjack. That involved simulating hundreds of thousands and even millions of blackjack games and seeing how different card counting strategies performed. We also explored the performance of batters in baseball over the last 100 years. Baseball is one of these great sports where there are incredible records, a huge amount of data, and it's a challenge to understand that, to see what things are going on over the very long term.

Thanks for your attention and thanks for watching my talking head. I hope you've learned a little bit about my research and a little bit about me. If you're interested in more, you can go to my website, had.co.nz, and if you've got any questions, of course, unfortunately I can't answer them right now, but please feel free to email me. Thank you.

![The slide lists http://had.co.nz/ and hadley@rice.edu. The speaker appears in a small video inset at the lower left.](images/00478.jpg)

Closing slide with contact information.
