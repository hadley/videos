# Graphical Inference for Infovis

Thanks. So, thanks first of all for coming out so early on a Thursday morning. I wanted to start with this quote from Francis Bacon because he recognised a little under 400 years ago that we as humans have this real problem with dealing with randomness, that we just love to make up stories about data.

In fact, we had a session here, so all of you are probably now great experts in making up stories, but we're also really good at making up stories not just about real findings, but also about randomness. So, I think this poses a really big question for infovis in general, and that is: Is what we see really there? How can we be sure that we're seeing signal, not some random artifact of our data collection process or our analysis process?

So, what I'm going to talk about today: graphical inference for infovis, some ideas from statistics. I'm Hadley Wickham, I'm a statistician at Rice University, and this is joint work with Di Cook, Heike Hofmann, and Andreas Buja.

So, I'm going to start off following on from my fast forward with Cookie Monster. What I would like you to do is spend a few seconds looking at these eight plots. Can you tell which of these plots is not like the others? Which of these plots just doesn't belong?

Okay, so hopefully you've come up with an idea yourself. I'm going to show you. So, the true plot is this one. How many people picked that one? Okay, great.

So, what I just showed you was seven plots of random or null data with one plot of the real data hidden amongst them. This is the real data. If you correctly picked this one, if you spotted it as being different, then we have some evidence that it really is different.

And in fact, if we follow a nice protocol, then we actually have rigorous formal statistical evidence that we have some true finding here. So, just using our Sesame Street skills, we can actually do formal statistical inference.

So, today I'm going to outline quickly the statistical justice system for you. I talk about this in more depth in the paper, but basically if you're familiar with hypothesis testing from statistics, it's really hard to understand, partly because the language is so convoluted.

So, I'm going to use a metaphor of the statistical justice system to make things simpler, and then talk about two protocols. First of all the lineup protocol, which gives us formal inference, and then the Rorschach protocol, which is a calibratory tool to help us learn what uncertainty looks like. And then I'll follow up with our plans for future work.

So, if you've ever taken a statistics class, and hopefully many of you have—the most common thing when you introduce yourself as a statistician, the most common thing that people say is, “I hated my statistics class in college.” So, one of the problems with statistics is we have such an arcane language. I'm not going to talk at all about hypothesis testing. I'm going to introduce the statistical justice system.

So, using a metaphor that we're all pretty familiar with, possibly from watching *Law & Order*. Instead of a null and alternative hypothesis, we're going to have the defense and the prosecution. The null and defense match up pretty well. These are the things kind of arguing the default, right? We need evidence to move away from these positions.

Then the null distribution becomes what innocence looks like. And the decision we make, instead of rejecting the null and failing to reject the null, this double negative, we now have nicely guilty and not guilty, right?

This is really familiar to us from the courtroom, right? If you're acquitted of a crime, the judge doesn't declare you innocent, right? They just say, well, we simply don't have enough evidence to convict you of this crime.

So, this is really the distinction between why we say failing to reject the null rather than accepting the alternative, right? We're saying the data is not guilty; we can't claim that it's innocent of some particular claim.

And then finally, one aspect of this metaphor that I particularly like is how we describe a p-value. So, a p-value now becomes: What's the probability that if we picked an innocent, a truly innocent person at random, a truly innocent data set at random, what's the probability that they would appear more guilty than the suspect?

Right? So, in some sense this is a little bit like how the criminal justice systems work. We're kind of comparing the behavior of the suspect to the behavior of what true innocence would do.

So, now I'm going to introduce the first protocol, the lineup, with another example. What I've got here is a comparative tag cloud comparing selected words from the first and sixth editions of Darwin's *Origin of Species*. And again, I've got one true data set hidden amongst five random data sets. So, five data sets generated under the null hypothesis that there's no difference.

So, can you spot which one is different? Maybe you'll notice this one here, a little bit different, right? Once we've identified it, maybe you can see that “vary” and “vary” are somewhat different to the others, and “believe” and “believe,” right? There's some difference there.

So, I'll talk about this a little bit more later, but of course there's some cognitive load in deciding whether these things are different or not. So, what do we do in this protocol? Well, the first thing we're going to do is generate n − 1 decoys. These are null data sets, data sets that are innocent, data sets that are generated under the null hypothesis.

Then we're going to plot them, hiding the real data randomly amongst them so we don't know where it is. Then we're going to show these plots to an impartial observer. Generally, if you're the person creating the plot, you're no longer impartial. You know what the real data looks like.

So, I'll talk again later about how we might be able to overcome that so you never see the real data first, but generally you're going to have to go to an impartial observer. Can they spot the data? And if they do, then you have true, rigorous, formal statistical evidence that there is a difference with p-value 1/n. So, typically we're going to take 20 plots so we get our favorite p-value of 0.05 if they do spot the correct difference.

In the paper we discuss some alternative situations. So, instead of using a single observer, you could use a jury of observers, perhaps giving them fewer plots but still getting a smaller p-value by combining the evidence from multiple observers.

So, I want to emphasize that the basic idea of comparing real to simulated or real to random data is not new. There's this really interesting paper in 1954 where they compare the distribution of galaxies from real data to the distribution from a model. Now, this is pretty amazing, right? In the '50s it's not like they could just plug this into their computer, you know, looking up random numbers would be coming from a random number table, and then they'd be manually cranking through all the correlations.

And again, some interesting work in the '60s from an AT&T researcher comparing real Mondrian paintings to an algorithm that generated Mondrian paintings. So, right? This idea of comparing real data to simulated data isn't new. What we're providing is this protocol which gives you formal statistical inference, right? So, you get a valid p-value out of it.

So, if we know what we're looking for, we can always use some kind of algorithm or mathematical test, right? And if we make some kind of weak to moderate assumptions, we can often show that this numerical test is the most powerful test you can come up with. So, this is what statisticians spend a lot of their time doing, right? Showing that there's no way you can do better than a t-test.

So, there's basically no way we can beat the classical tests. But we're not really trying to, right? The idea of visual inference is that it allows us to test a much wider set of hypotheses, and it's sort of an omnibus test, testing many possible things at once. And it allows us, even when we don't really know what we're looking for beforehand, to identify whether that's a significant difference or not.

So, this is really useful for exploratory situations, right? When you don't know what you're looking for already. That said, we've been recently doing some work comparing the power of the visual test to the classical tests.

So, in these plots the green line is the classical mathematical test, and the red lines are the power. The takeaway message here is the difference between these lines isn't too big, right? So, we know we have to give up some power when we use these visual tests, but it seems like we're not giving up a lot of power, but we get a lot more in return.

So, this is related to the idea of resistance or robustness in statistical tests, that sometimes we want to give up some power in order to relax our assumptions. So, how can we apply this in other situations, more than just scatterplots or tag clouds? Well, the basic idea is we need to identify the question or questions that we might use a plot to answer.

So, for example, in a choropleth map, what we're probably asking is, is there a spatial trend? So, the null hypothesis in that case, the case we need evidence to explain away from, is that there's no spatial pattern, right? That the location and the additional variable are uncorrelated or independent.

So, in that situation we can again do a lineup. So, here I've got one plot of the real data hidden amongst eight made-up data sets, eight null data sets. Can you spot the real data? Who thinks they've got it?

So, I think this one's a little harder, but maybe if I point it out to you now, number three, right? We've got this pattern that on the southwest border of Texas, it's generally light, and we've got this kind of river of darker values going down the bottom. So, if you didn't pick this, you might think, well, this methodology is rubbish, right? Because I didn't get it right.

So, there's sort of two responses to that. So, first of all, this is definitely suboptimal conditions, right? You're miles away, this projector isn't particularly good, right? When it's in front of your screen, that's much more useful.

It also again raises these issues of power, and so one thing we want to think about when we're thinking about what graphic should we use is: Is this the most appropriate graphic to pick out the type of pattern we're looking for? So, choropleths have a bad rap. They're not too bad in Texas because all the counties are basically the same size, although of course we've got some big differences in population.

So, if you didn't pick it up the first time, in this case you've only got a p-value of 1/9, right? If you did pick it, that's 0.11. So, maybe you'd want to repeat it again. So, who can spot the real data this time?

Right? So, we've got this real big problem that once we've seen the plot, we're no longer impartial. We can't repeat it with ourselves. So, we talk more about this in the paper, but to be rigorous, right, to follow this formal protocol, once you've seen the data, you can't be the judge, right? You can't be both the judge, jury, and executioner if you want formal inference.

So, in this case, you know, this is a sort of case where you want to take it to a colleague and say, you know, “Can you spot this?” So, I'll talk a little bit more shortly about the training side of this.

So, I also just want to quickly note that we have a reference implementation in R code. So, if you don't use R, that's not particularly the point of this. This is just to show the kind of the basic ideas. Pretty easy to implement in code and pretty easy for R users to use if they want to.

The next protocol is the Rorschach. So, the idea here is how can we calibrate our intuition, right? We know our intuition for randomness is bad. How can we train it to be better?

So, here are nine histograms. These are just histograms of uniform data between 0 and 1, 100 numbers drawn from that, binned up into 10 bins. Right? So, this is from a uniform distribution.

You kind of intuitively expect numbers from a uniform distribution are going to be uniform, right? But of course they're not. So, I think it's pretty easy to make this mistake when you're looking at your data. You've just plotted your data from 100 observations and you say, “Oh, there's a big dip here. Maybe that's something I need to explain or explore,” right?

So, unless you have that calibration, unless you have some awareness of what pure noise looks like, it's easy, very easy to overinterpret your findings. So, the idea of the Rorschach is this is a tool to help train your intuition so that you can do better.

So, one of our hypotheses is that something that really differentiates a novice from an expert data analyst is this sort of awareness of what the null distribution looks like. So, a novice might be far more likely to claim that this is a real finding, where an expert data analyst, over the course of their training, of their experience, they've become better calibrated to uncertainty and they're less likely to make a claim about something that doesn't really exist.

So, of course what I've shown you and what I talk about in the paper really is just the start. We've only just started to explore what the properties of these tests are. There's a huge amount of future work we'd like to explore.

So, one thing in particular we're interested in is how can we add this in at a very fundamental level to visualization software? So, how can we ensure that when you're using a visualization tool, it only ever shows you the real data embedded amongst a set of null plots, right? This is probably more strict than you want to be on a day-to-day level, but perhaps for very important tasks, you want to be very, very careful about making false claims.

So, again by analogy to the justice system, right? If you're deciding whether someone should get the death penalty versus a $50 fine, you really want to be much more careful about your evidence, right? And spend much more time on that.

We're also interested in answering this question: Does the Rorschach actually help? Can we use this to train people? What influence does it have? As well as what's the kind of current differences? How does a statistician or an expert data analyst compare to an introductory undergrad who's maybe just taken their first statistics course?

And then finally we're also interested in the Rorschach and randomness: What are the patterns that people are responding to? So, when people look at random noise and make up a story about it, what are the kind of the particular things that they are focusing on? So, we're hoping that this might give us some insight into what's going on with the perception of randomness.

So, that's my future work. Thanks for coming along again this morning, and hopefully you can start to use this in your own work, right? The paper, I've tried to make it as easy to understand what statistical inference is, and this provides a very simple toolkit. You can use it in a wide variety of situations without any kind of nasty statistical mathematics. So, thank you.

Hi Hadley, Jeff Heer from Stanford. Thanks for a really interesting talk. I did have one question though regarding the formulation of a p-value as 1/n plots.

So, for example, if you show me 20 plots as opposed to, say, four, I'm going to have many more examples of what randomness looks like. I might actually be able to triangulate what's different more easily. So, I was wondering if you could give us some insight into your claim that these p-values are sort of rigorous statistical results.

Yeah, so that's a good question. I mean, we're basically making the assumption of, in some way, a perfect untiring observer. And of course, I mean, as you do more plots, right, your p-value is going to get smaller, right? That's just as you kind of work harder, I think that's a reasonable behavior to have.

So, our paper in the Philosophical—I can't even remember the name of the journal—Philosophical Trans somethings or other of the Royal Transactions of the Royal Philosophical Society goes into this in more detail, but we're pretty sure that this is actually, you know, a rigorous p-value under, you know, the conditions that we describe.

Hi Hadley, Homer Strong from Kometrics. I was wondering what exactly is the formulation of the null hypothesis in all these cases? Since usually the null hypothesis is, like, one of the moments might not be equal or there's an inequality, but so what are you using as a null hypothesis?

Yeah, so that's a really good question. We talk about that more in the paper. You know, identifying the null distribution is much like playing the role of a defense in a trial, right? You've got to identify kind of a priori what do we believe.

So, we talk about you can do pretty simple or strong null hypotheses, like as in independence, or you might have some more complicated model that you might believe that that's the null hypothesis. So, it's kind of that's up to you, and yeah, we provide a little bit of advice about picking that in the paper.

Also, just sort of curiosity, do you support supplying your own alternative hypotheses if you want to test something besides the opposite of the null? Like one-sided tests, for example.

That's an interesting question.

So, yeah, you could just generate numbers from a different distribution if you did have a specified alternative in mind. Thank you.

Hi, Emerson Murphy-Hill, North Carolina State University. I was surprised you didn't say anything about the choice of visualization. It would seem that if you got to choose a sufficiently obscure visualization, you could sort of hide the differences between the real data and the random data, and thus you could improve the likelihood that the person, the unbiased observer, would pick out randomness rather than the right answer.

So, I kind of touched on this. This is the idea of power, right? If there really is a difference, what's the probability you pick it up? We sort of don't talk about that so much because that's what the entire infovis community is doing, right? Everyone's coming up with graphics that really help find out what's different.

What we're trying to focus on is pulling that back. Can we say, is it really different? Is it something that reflects the underlying phenomenon, or is it just an attribute of our randomization? But yeah, obviously plot choice is really important, and you could just do a scatterplot with a single point on it, right? That looks identical if you wanted to manipulate things.

Okay, thanks, Hadley, for a great talk.
