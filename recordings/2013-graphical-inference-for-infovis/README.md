# Graphical Inference for Infovis

I wanted to start with this quote from Francis Bacon because he recognised a little under 400 years ago that we as humans have this real problem with dealing with randomness, that we love to make up stories about data.

![A quotation attributed to Bacon in 1620 says people suppose more order and uniformity than exists and invent relationships that are not there.](images/00002.jpg)

Francis Bacon on perceived patterns

In fact, we had a session here, so all of you are probably now great experts in making up stories, but we're also really good at making up stories not just about real findings, but also about randomness. I think this poses a big question for infovis in general, and that is: Is what we see really there? How can we be sure that we're seeing signal, not some random artifact of our data collection process or our analysis process?

![The question “Is what we see really there?” appears prominently over the Bacon quotation.](images/00038.jpg)

Questioning what we see

What I'm going to talk about today: graphical inference for infovis, some ideas from statistics. I'm Hadley Wickham, I'm a statistician at Rice University, and this is joint work with Di Cook, Heike Hofmann, and Andreas Buja.

I'm going to start off following on from my fast forward with Cookie Monster. What I would like you to do is spend a few seconds looking at these eight plots. Can you tell which of these plots is not like the others? Which of these plots doesn't belong?

![Eight similar arch-shaped scatterplots are arranged in two rows of four, inviting viewers to pick one that differs from the rest.](images/00066.jpg)

Which plot does not belong?

Hopefully you've come up with an idea yourself. I'm going to show you. The true plot is this one. How many people picked that one? Great.

What I showed you was seven plots of random or null data with one plot of the real data hidden amongst them. This is the real data. If you correctly picked this one, if you spotted it as being different, then we have some evidence that it really is different.

![The selected scatterplot shows a dense arch of points, rising in the middle and falling at both ends. The slide says it was one real plot among seven null plots.](images/00105.jpg)

Identifying the real data plot

In fact, if we follow a nice protocol, then we have rigorous formal statistical evidence that we have some true finding here. Using our Sesame Street skills, we can do formal statistical inference.

Today I'm going to outline quickly the statistical justice system for you. I talk about this in more depth in the paper, but if you're familiar with hypothesis testing from statistics, it's really hard to understand, partly because the language is so convoluted.

I'm going to use a metaphor of the statistical justice system to make things simpler, and then talk about two protocols. First of all, the lineup protocol, which gives us formal inference, and then the Rorschach protocol, which is a calibratory tool to help us learn what uncertainty looks like. Then I'll follow up with our plans for future work.

![The words “Hypothesis testing?” appear over a photograph of a judge’s gavel, introducing the courtroom metaphor.](images/00170.jpg)

Hypothesis testing and the courtroom

If you've ever taken a statistics class, and hopefully many of you have—the most common thing that people say when you introduce yourself as a statistician is, “I hated my statistics class in college.” One of the problems with statistics is we have such an arcane language. I'm not going to talk at all about hypothesis testing. I'm going to introduce the statistical justice system.

Using a metaphor that we're all pretty familiar with, possibly from watching *Law & Order*. Instead of a null and alternative hypothesis, we're going to have the defense and the prosecution. The null and defense match up pretty well. These are the things arguing the default. We need evidence to move away from these positions.

![The slide pairs the null hypothesis with the defence and the alternative hypothesis with the prosecution.](images/00201.jpg)

Hypotheses as opposing sides

Then the null distribution becomes what innocence looks like. And the decision we make, instead of rejecting the null and failing to reject the null, this double negative, we now have nicely guilty and not guilty.

![The comparison expands: the null distribution corresponds to innocents, rejecting the null to guilty, and failing to reject it to not guilty.](images/00226.jpg)

Decisions in the statistical justice system

This is familiar to us from the courtroom. If you're acquitted of a crime, the judge doesn't declare you innocent. They say, we simply don't have enough evidence to convict you of this crime.

This is the distinction between why we say failing to reject the null rather than accepting the alternative. We're saying the data is not guilty; we can't claim that it's innocent of some particular claim.

Finally, one aspect of this metaphor that I particularly like is how we describe a p-value. A p-value now becomes: What's the probability that if we picked a truly innocent person at random, a truly innocent data set at random, they would appear more guilty than the suspect?

![The slide pairs the null and alternative hypotheses with defence and prosecution, and rejecting or failing to reject the null with guilty or not guilty. It describes the p-value as the probability that a truly innocent dataset would look as guilty as the suspect.](images/00259.jpg)

Hypothesis testing as a criminal justice analogy.

In some sense this is a little bit like how the criminal justice systems work. We're comparing the behavior of the suspect to the behavior of what true innocence would do.

## Line up

I'm going to introduce the first protocol, the lineup, with another example. What I've got here is a comparative tag cloud comparing selected words from the first and sixth editions of Darwin's *Origin of Species*. Again, I've got one true data set hidden amongst five random data sets. Five data sets generated under the null hypothesis that there's no difference.

![Five side-by-side tag clouds compare words from the first edition in red and the sixth in blue. The slide says one shows the true data and four were generated under the null hypothesis, and asks viewers to spot the true data.](images/00296.jpg)

A lineup of Darwin tag clouds.

Can you spot which one is different? Maybe you'll notice this one here, a little bit different. Once we've identified it, maybe you can see that “vary” and “vary” are somewhat different to the others, and “believe” and “believe.” There's some difference there.

![A box highlights the fourth cloud from the left. In it, the red “very” is noticeably larger than the blue “very,” and the red “believe” is larger than the blue “believe.”](images/00331.jpg)

The identified tag cloud.

I'll talk about this a little bit more later, but of course there's some cognitive load in deciding whether these things are different or not. What do we do in this protocol? The first thing we're going to do is generate n − 1 decoys. These are null data sets, data sets that are innocent, data sets that are generated under the null hypothesis.

![A slide outlines generating n−1 null decoys, plotting them with randomly positioned real data, and asking an impartial observer to identify it. A correct identification provides evidence of a difference, with p-value 1/n.](images/00350.jpg)

The visual inference protocol.

Then we're going to plot them, hiding the real data randomly amongst them so we don't know where it is. Then we're going to show these plots to an impartial observer. Generally, if you're the person creating the plot, you're no longer impartial. You know what the real data looks like.

I'll talk again later about how we might be able to overcome that so you never see the real data first, but generally you're going to have to go to an impartial observer. Can they spot the data? If they do, then you have true, rigorous, formal statistical evidence that there is a difference with p-value 1/n. Typically we're going to take 20 plots so we get our favorite p-value of 0.05 if they do spot the correct difference.

In the paper we discuss some alternative situations. Instead of using a single observer, you could use a jury of observers, perhaps giving them fewer plots but still getting a smaller p-value by combining the evidence from multiple observers.

I want to emphasize that the basic idea of comparing real to simulated or real to random data is not new. There's this really interesting paper in 1954 where they compare the distribution of galaxies from real data to the distribution from a model. This is pretty amazing, right? In the '50s it's not like they could just plug this into their computer: looking up random numbers would be coming from a random number table, and then they'd be manually cranking through all the correlations.

![Two side-by-side square fields of dots show synthetic and actual galaxy distributions. Both have uneven concentrations of points; the slide does not label which is which.](images/00436.jpg)

A 1954 comparison of galaxy distributions.

And again, some interesting work in the '60s from an AT&T researcher comparing real Mondrian paintings to an algorithm that generated Mondrian paintings. This idea of comparing real data to simulated data isn't new. What we're providing is this protocol which gives you formal statistical inference. You get a valid p-value out of it.

![The slide contrasts numerical tests designed for a known target with visual inference, which can be used for general tasks even when the feature of interest is not known in advance.](images/00470.jpg)

Visual inference versus classical tests.

If we know what we're looking for, we can always use some kind of algorithm or mathematical test. And if we make some kind of weak to moderate assumptions, we can often show that this numerical test is the most powerful test you can come up with. This is what statisticians spend a lot of their time doing: showing that there's no way you can do better than a t-test.

There's no way we can beat the classical tests. But we're not really trying to, right? The idea of visual inference is that it allows us to test a much wider set of hypotheses, and it's an omnibus test, testing many possible things at once. And it allows us, even when we don't know what we're looking for beforehand, to identify whether that's a significant difference or not.

This is really useful for exploratory situations, when you don't know what you're looking for already. That said, we've been recently doing some work comparing the power of the visual test to the classical tests.

![Four plots compare power across values of β for two noise levels and two sample sizes. The red dashed visual-test curves generally track the green theoretical-test curves, with both dipping near β = 0.](images/00523.jpg)

Comparing the power of visual and theoretical tests.

In these plots the green line is the classical mathematical test, and the red lines are the power. The takeaway message here is the difference between these lines isn't too big. We know we have to give up some power when we use these visual tests, but it seems like we're not giving up a lot of power, but we get a lot more in return.

This is related to the idea of resistance or robustness in statistical tests, that sometimes we want to give up some power in order to relax our assumptions. How can we apply this in other situations, more than just scatterplots or tag clouds? The basic idea is we need to identify the question or questions that we might use a plot to answer.

![A table pairs choropleth maps with spatial trends, treemaps with distributions across higher-level categories, scatterplots with independence, and time series with trends in mean or variability.](images/00560.jpg)

Questions for different plot types

For example, in a choropleth map, what we're probably asking is, is there a spatial trend? The null hypothesis in that case, the case we need evidence to explain away from, is that there's no spatial pattern: that the location and the additional variable are uncorrelated or independent.

![Nine numbered maps show Texas counties in shades of green and yellow. One contains the real data; the other eight show null datasets.](images/00592.jpg)

A lineup of Texas choropleth maps

In that situation we can again do a lineup. Here I've got one plot of the real data hidden amongst eight made-up data sets, eight null data sets. Can you spot the real data? Who thinks they've got it?

I think this one's a little harder, but maybe if I point it out to you now, number three, right? We've got this pattern that on the southwest border of Texas, it's generally light, and we've got this kind of river of darker values going down the bottom. If you didn't pick this, you might think, well, this methodology is rubbish, right? Because I didn't get it right.

![A border highlights map 3. Its southwest border is generally light, with a band of darker values toward the bottom.](images/00627.jpg)

The real-data map is revealed

There's two responses to that. First of all, this is definitely suboptimal conditions, right? You're miles away, this projector isn't particularly good. When it's in front of your screen, that's much more useful.

It also again raises these issues of power, and one thing we want to think about when we're thinking about what graphic should we use is: Is this the most appropriate graphic to pick out the type of pattern we're looking for? Choropleths have a bad rap. They're not too bad in Texas because all the counties are basically the same size, although of course we've got some big differences in population.

If you didn't pick it up the first time, in this case you've only got a p-value of 1/9, right? If you did pick it, that's 0.11. Maybe you'd want to repeat it again. Who can spot the real data this time?

![The nine maps are rearranged, with the previously identified pattern now appearing in the center. Seeing it before makes it difficult to judge the new lineup impartially.](images/00682.jpg)

A second lineup of Texas maps

We've got this real big problem that once we've seen the plot, we're no longer impartial. We can't repeat it with ourselves. We talk more about this in the paper, but to be rigorous, to follow this formal protocol, once you've seen the data, you can't be the judge. You can't be both the judge, jury, and executioner if you want formal inference.

![Map 5 is outlined in black. An overlaid message says that once we’ve seen the plot, we’re no longer impartial.](images/00688.jpg)

A lineup of nine maps.

In this case, this is a case where you want to take it to a colleague and say, “Can you spot this?” I'll talk a little bit more shortly about the training side of this.

![The slide identifies nullabor as a reference implementation. Example code loads nullabor and ggplot2, then creates a faceted lineup using a quadratic null model.](images/00723.jpg)

R code for the lineup protocol.

I also want to quickly note that we have a reference implementation in R code. If you don't use R, that's not particularly the point of this. This is to show the basic ideas. Pretty easy to implement in code and pretty easy for R users to use if they want to.

## Rorschach

The next protocol is the Rorschach. The idea here is how can we calibrate our intuition? We know our intuition for randomness is bad. How can we train it to be better?

![The slide proposes showing only null plots to help people recognize variation in random data. It also notes that undergraduates anecdotally focus too much on outliers.](images/00744.jpg)

Calibrating intuition with null plots.

![A three-by-three grid of histograms shows roughly even counts across values from 0 to 1, with small variations between bins.](images/00752.jpg)

Nine histograms of uniform data.

Here are nine histograms. These are histograms of uniform data between 0 and 1, 100 numbers drawn from that, binned up into 10 bins. This is from a uniform distribution.

You intuitively expect numbers from a uniform distribution are going to be uniform. But of course they're not. I think it's pretty easy to make this mistake when you're looking at your data. You've plotted your data from 100 observations and you say, “Oh, there's a big dip here. Maybe that's something I need to explain or explore.”

Unless you have that calibration, unless you have some awareness of what pure noise looks like, it's easy, very easy to overinterpret your findings. The idea of the Rorschach is this is a tool to help train your intuition so that you can do better.

One of our hypotheses is that something that differentiates a novice from an expert data analyst is this awareness of what the null distribution looks like. A novice might be far more likely to claim that this is a real finding, where an expert data analyst, over the course of their training, of their experience, they've become better calibrated to uncertainty and they're less likely to make a claim about something that doesn't exist.

## Future work

Of course what I've shown you and what I talk about in the paper is just the start. We've only just started to explore what the properties of these tests are. There's a huge amount of future work we'd like to explore.

![The slide lists questions about integrating visual inference into software, the effects of training and expertise, and the patterns people notice.](images/00842.jpg)

Future work on visual inference.

One thing in particular we're interested in is how can we add this in at a very fundamental level to visualization software? How can we ensure that when you're using a visualization tool, it only ever shows you the real data embedded amongst a set of null plots? This is probably more strict than you want to be on a day-to-day level, but perhaps for very important tasks, you want to be very careful about making false claims.

Again by analogy to the justice system, if you're deciding whether someone should get the death penalty versus a $50 fine, you want to be much more careful about your evidence and spend much more time on that.

We're also interested in answering this question: Does the Rorschach help? Can we use this to train people? What influence does it have? As well as what's the current differences? How does a statistician or an expert data analyst compare to an introductory undergrad who's maybe just taken their first statistics course?

Finally, we're also interested in the Rorschach and randomness: What are the patterns that people are responding to? When people look at random noise and make up a story about it, what are the particular things that they are focusing on? We're hoping that this might give us some insight into what's going on with the perception of randomness.

That's my future work. Thanks for coming along again this morning, and hopefully you can start to use this in your own work. The paper, I've tried to make it as easy to understand what statistical inference is, and this provides a very simple toolkit. You can use it in a wide variety of situations without any nasty statistical mathematics. Thank you.

## Q&A

**Audience:** Hi Hadley, Jeff Heer from Stanford. Thanks for a really interesting talk. I did have one question though regarding the formulation of a p-value as 1/n plots.

For example, if you show me 20 plots as opposed to, say, four, I'm going to have many more examples of what randomness looks like. I might be able to triangulate what's different more easily. I was wondering if you could give us some insight into your claim that these p-values are rigorous statistical results.

**Hadley:** That's a good question. We're making the assumption of, in some way, a perfect untiring observer. And of course, as you do more plots, your p-value is going to get smaller. That's as you work harder, I think that's a reasonable behavior to have.

Our paper in the Philosophical—I can't even remember the name of the journal—Philosophical Trans somethings or other of the Royal Transactions of the Royal Philosophical Society goes into this in more detail, but we're pretty sure that this is a rigorous p-value under the conditions that we describe.

**Audience:** Hi Hadley, Homer Strong from Kometrics. I was wondering what exactly is the formulation of the null hypothesis in all these cases? Since usually the null hypothesis is, like, one of the moments might not be equal or there's an inequality, but what are you using as a null hypothesis?

**Hadley:** That's a really good question. We talk about that more in the paper. Identifying the null distribution is much like playing the role of a defense in a trial. You've got to identify a priori what we believe.

We talk about how you can do pretty simple or strong null hypotheses, like independence, or you might have some more complicated model that you might believe is the null hypothesis. That's up to you, and we provide advice about picking that in the paper.

**Audience:** Also, out of curiosity, do you support supplying your own alternative hypotheses if you want to test something besides the opposite of the null? Like one-sided tests, for example.

**Hadley:** That's an interesting question.

You could generate numbers from a different distribution if you did have a specified alternative in mind. Thank you.

**Audience:** Hi, Emerson Murphy-Hill, North Carolina State University. I was surprised you didn't say anything about the choice of visualization. It would seem that if you got to choose a sufficiently obscure visualization, you could hide the differences between the real data and the random data, and thus you could improve the likelihood that the person, the unbiased observer, would pick out randomness rather than the right answer.

**Hadley:** I touched on this. This is the idea of power: if there really is a difference, what's the probability you pick it up? We don't talk about that so much because that's what the entire infovis community is doing. Everyone's coming up with graphics that really help find out what's different.

What we're trying to focus on is pulling that back. Can we say, is it really different? Is it something that reflects the underlying phenomenon, or is it just an attribute of our randomization? But obviously plot choice is really important, and you could do a scatterplot with a single point on it. That looks identical if you wanted to manipulate things.

**Moderator:** Thanks, Hadley, for a great talk.
