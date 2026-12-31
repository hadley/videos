# RStudio: 2022 and Beyond

So to sum up, we think we've got a really good foundation towards a sustainable model for funding open source scientific software. And we want to do that by creating this long-term, thriving, trustworthy company that's hopefully going to be around 100 years from now.

And 100 years is a long time. Programming has only been around for 70 years. Data science, charitably, has been around for 30 years. The languages today like R and Julia and Python, are they going to be popular even in 30 years or 50 years, let alone 100 years? So it's pretty clear that as much as we individually love specific programming languages, to thrive in the long term, the mission of the company has to be broader than that.

And I think you can kind of see that today already. Like one language is not enough for most data scientists because most data scientists have to use SQL and something else. And many teams use a combination of R and Python. And as soon as those teams want to interop with the rest of the company, even more languages come onto the table. And we believe this is a fundamental property of software: there's never going to be one language to rule them all.

And so the best tools have to take this into account. And I think we're already seeing this in open source tools like Torch and TensorFlow, which are tools for doing deep learning, machine learning, where you express your model in a human-friendly language, a language designed to interact with humans like R or Python, and behind the scenes your model is converted into something very high performance.

Or Stan, very similar to Torch and TensorFlow, but a more statistical computing environment, really helps fit many Bayesian models. You define your model in a high-level language like R or Python or Stan or MATLAB, and then behind the scenes that's converted to something very performant.

Or Arrow by our friends at Voltron Data. Arrow is a data format designed so that different languages can collaborate on literally the same data in memory, so there's none of this kind of expensive copying or transforming, that the different languages can collaborate on exactly the same data set.

And we're very much inspired by R. R is not a language driven by purity of its philosophy. R is a language designed to get shit done. And it's been like this from day one.

S, the precursor to R, was designed by statisticians at Bell Labs who had all these little Fortran programs that each tackled a little bit of the data science or the statistical analysis problem, but they needed some toolkit to join them together. So R from day one has always been about building bridges, combining tools to get things done.

And even our pro products are kind of already multilingual. Like RStudio Workbench, of course it supports RStudio IDE, but it also supports Jupyter Notebooks, JupyterLab, and Visual Studio Code. RStudio Connect, of course it can deploy Shiny apps and R Markdown documents, but it can also deploy Jupyter Notebooks and Flask APIs and Dash and Streamlit apps. RStudio Package Manager is not just about R packages, it's also about Python packages.

But there's something about those names. Like RStudio was a great name for the company when our one product was literally a studio for writing R code. But over the last few years, that name has started to feel increasingly constraining. So today, very excited to announce that RStudio is becoming Posit.

So Posit is a real word. Admittedly, it's a bit of an obscure word, but it means to put forth an idea, to pretend that something is true so that you can argue about it. And this is literally what data scientists do. They posit hypotheses so that they can test or evaluate them with data.

So why do we like this name? Well, it's a real word and it's authentic. Like it's literally what you all do. It's specific. It's not some gobbledygook series of letters that could mean anything, but it also feels generic enough to last us for a long time to come. And if you know anything about my personal package naming philosophy, you'll also know it makes me very happy that it's exactly five letters long.

So as well as the new name Posit, we have a new logo which evokes the greater than or less than symbols of statistics and mathematics, the angle brackets of HTML, the greater than sign that you see in the console all the time, but also this idea that weaving together different tools, different languages, different environments, different skills is stronger than they are alone.

So how did we get this name? It was a lot of work. We partnered with a branding agency who did a lot of research talking to RStudio employees, our customers, community members, trying to figure out who we are as a company, what's our DNA.

Then that went on to a bunch of brainstorming. I think they brainstormed over 500 names. That got weeded down to about 80, which we looked at. We shortlisted about 500, kind of sat on it for about a week, but Posit very, very quickly kind of rose to the top.

So what does this mean? Well, for our pro products, not much. As I said, they already support multiple languages. They're not really going to change.

But hopefully now it's a little bit easier to tell that multilingual story if you're an R user embedded in a Python-heavy team or org. Hopefully it's a little bit easier to get your colleagues to take a look at Posit than it would be to get them to take a look at RStudio. And over time, in the coming months, the names of our products will change to Posit Connect, Posit Workbench, Posit Package Manager, and so on.

What about for open source?

Well, the IDE is already multilingual, not just R and Python, but it supports C and C++ and JavaScript and HTML and a bunch of other stuff. Keep doing that, but we're also going to increase our investments in Visual Studio Code.

For R Markdown, it is evolving to Quarto. You're going to hear a lot about Quarto at this conference. Highly recommend you come back tomorrow for Julia and Mine's keynote, which is going to be all about Quarto. But basically, very, very briefly, Quarto is like R Markdown, but designed from the foundations to be multilingual, not just R or Python, but any language that might come along in the future.

The tidymodels, MLverse, and MLOps, these are already fundamentally about connecting different systems and languages and paradigms. That will keep going, just be more of the same.

For Shiny, well, that is a very good question. And if you want to find out the answer, you'll have to wait for Joe's keynote this afternoon.

What about the tidyverse? Well, I still believe that R is the best language for interactive data science. We're not going to stop investing in it. I will learn a little bit about Python, but I'm not going to stop writing R code.

But of course, we're also going to broaden our focus a little bit, start doing little experiments about how we can help folks in other language communities. And you can expect us to hire more people who are multilingual.

Now, most importantly, the question you've all been asking yourself: what does this mean for stickers? Well, most excitingly, if you look underneath your seat—it's really wedged under there, so you might have to do this after the talk—but you'll find not only a new Posit sticker, but also kind of a commemorative RStudio sticker to recognize the name that stood us in good stead for so long. One lucky audience member will also find a golden ticket, which is a free registration to the conference next year.

We're still pausing for excited hugs.

So Hadley talked a little bit about the current projects we're working on and where those stand and what you can expect to see over the next couple few years. But I wanted to address very, very big picture where we're going long term. And I think you can just look at our mission and see that we've written it with a much broader scope than data science. And as we grow, we would like to apply this solution to funding open source scientific software as broadly as we can.

Now, that said, we are very decisively oriented toward data science today and that will not change anytime soon. You can see in Quarto, which overlaps with data science but also kind of gets into a broader focus on scientific communication, we'll be investing in that quite a bit. But I would say for the next five or 10 years, I think these are the areas of investment you're going to see us work within.

Now, over time, over a longer period of time, we'll certainly be looking for opportunities to do more and contribute more. We don't know what that looks like right now, but we'll definitely be on the lookout for it.

And so kind of going back to our journey and revising the language a little bit to be phrased a little more generally to talk about science, for me and for my colleagues at RStudio and the company, I hope for all of you and the broader R community, I am very excited about the opportunity to take all the things that we love about R and RStudio and bring them to everyone. That's what I'm really excited about. So I hope we can all do that together.

We don't have a website yet for the new company, but there's a little bit of a placeholder website you'll see there. Thanks, JJ.
