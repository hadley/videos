# In conversation: Analysis Workflows

Our next session is one that I'm very excited for. I think it was the highlight of my WOMBAT last year. We're welcoming back again Cynthia Huang, who is going to be leading a panel discussion on some topical issues. This is going to be about analysis workflows with AI. So please get excited.

I'll give Cynthia the opportunity to introduce Hadley and Damion, but I'll introduce Cynthia. Cynthia and I work a lot together. So that `mixtime` work that I was talking about before is essentially our joint baby and idea. And more recently, that `ggtime` stuff that we skipped that you should definitely check out, we just finished writing a paper about it last week. And a lot of the design ideas were sketched out together frantically in an office.

So I have a lot of admiration for Cynthia. She has a lot of big ideas, and I'm sure that she'll be able to lead a very insightful discussion. So please join me in thanking and welcoming the panel group.

Thank you very much. Just checking, is this microphone working?

Yeah.

Thank you for the very kind introduction, Mitch. And I would like to take this opportunity to introduce our two panelists, Damion, Hadley. You're known by a lot of people in the room, I think, but in case some of you don't already know, Damion is a statistical data scientist who's worked across academia and industry across a lot of different statistical applications. He looks after the business analytics capstone project and industry engagement at EBS.

And Hadley is known by many of you for various roles, including chief scientist at Posit. He's done a lot of work on tools for making data science just easier, better, more wonderful, more fun. And as a little plug, a year or two ago, I had Hadley on the Random Sample Podcast to talk about data science tool design as well.

So it's clear that both of you have a lot of experience with data analysis, analysis workflows, but we don't know so much. Well, Hadley, you've talked a lot about this in recent times, so maybe I will start with Damion, but can you tell the audience a bit about how you describe your appetite for, experience with using AI in data work and in analysis workflows? Damion.

Thanks, Cynthia. It's a good question. Gemini, I'm on a panel discussion. How do I use AI?

You can use AI to instantly synthesize complex topics.

No, that's not what we're here for. That's not how I use AI, although I might use it for preparing for such things. Apparently I've been asked to be on this panel to be the conservative voice, so I'll do my best to be the cranky uncle.

So I use AI in many ways, a lot of the ways that you've seen already, so for coding, for drafting things, for synthesizing ideas together, for brainstorming. So I'm sure many of you have done that sort of thing, so probably pretty familiar. Maybe it's more useful to say what I don't use AI for, just to get a sense of where the boundary is for me.

I don't let it see my emails at all. I don't let it see personal and private information. Anything that's important that I care about, I tend to do on my own. So for important pieces of writing, maybe I'll do a first draft or brainstorm, but I find that pretty much every time I end up rewriting everything. So maybe it's okay as a first draft to get things going, but in the end, I find that it's in my voice.

And perhaps it's just me not using AI to its full potential, but I find that there's sort of a boundary: for things that I really end up caring about, I end up working on myself and putting lots of time in. So if I wanted to summarize it, I do use it to try to speed up sort of mechanical tasks, but the idea of AI saving time, I mean, that's sort of literally true, but I don't think it's the right perspective. It's not like I finish my work at 2:00 p.m. and I can clock off. That sort of cartoon view is not how I experience it.

Rather, I think of it as a way of improving the quality of my work. It lets me do more or speed up things that help me spend more of my time thinking and judging and pushing the quality of my work. So for example, I'll end up rewriting whatever AI gives me. So I sort of still spend lots of time on it, but the end product is probably better than what I would have started off with if I had to do it completely on my own. So I think of it as improving quality rather than increasing quantity or saving time. So I think that's a more accurate description of my experience using AI.

I think that there's a couple of really interesting points there that I will want to come back to, this notion of saving time and quality, particularly in the context of data analysis. But before we sort of dive in there, I think, Hadley, if you could sort of briefly describe for the audience your overall sort of experience using AI, but more specifically with data analysis, how do you think about when to use AI for data analysis, how it sort of fits in in your understanding of analysis workflows?

Yeah, I mean, the sad reality is I don't do much data analysis anymore. And when I do it, I need to use AI to remember what tidyverse functions exist. But I mean, day to day, most of my work using AI is software engineering, so it's probably producing 90% now of the R code that I write, or it's at least informed by AI, if not outright written by it.

It's been a massive accelerator for me for doing simple bug fixes where, once the solution exists, it's very fast for me to verify that it's correct and it kind of looks okay. And that's enabled me to fix bugs that people have reported sometimes up to 10 years ago, and they're now finally getting fixed.

For bigger stuff, I have also done some experiments. I'm working on some kind of new tooling that is in Rust, which is a programming language I'm not fluent in. I can kind of read and understand it. And there that's been kind of pushing myself to see—is this still going?

Yeah.

Pushing myself to kind of figure out: does software craftsmanship still matter? Like, should you still care about the quality of your code? And I really, really, really want the answer to be yes, like it is really important to care about your code. But it feels like the ways in which you can express that care are changing. It's no longer so important to be intimately involved with every detail of the code, and you can now maybe kind of think about it at a higher level.

Interesting. So I think, you know, in both of your answers, we're getting sort of this notion of a higher level of abstraction, thinking about the quality of work, not necessarily just mechanically finishing work. It raises this question: this panel is nominally about AI and data analysis. And Hadley, you said you don't actually get to do data analysis that often. Damion, you see a lot of students doing data analysis, for instance.

And I think a sort of maybe useful detour in this discussion is how do you actually think about what is data analysis, right? What are the types of tasks that you consider part of data analysis? If I ask you specifically, Damion, right? You said it speeds up these mechanical tasks. What are an example or a couple of examples of mechanical tasks that you think about in data analysis, and what do you really want to keep for yourself?

So what is data analysis? That's a good question. And what are we speeding up? I think data analysis is the bit where, for me, you're getting the real world, you're getting measurements, and then you're interacting with it with statistical techniques and other techniques. It's where we're trying to grapple and understand and translate a real-world problem into ways that we can answer it.

And in many descriptions of this, there's like a flow or a feedback sort of loop where you look at what you've got, you learn something, you feed that back into what model you fit or what visualization you look at. So what we can do with AI tools is we can speed that process up. We get many more goes at going through that iteration. So it enables us to try out more things more easily.

And the sort of things that we're speeding up are mechanical steps like transforming data in a particular way or fitting a particular visualization. Maybe I have this idea: I can describe I want this type of chart and I want these plots there, and I don't want to have to remember every single bit of ggplot code, but I can describe it and it'll very quickly write that out. And I can check it, I can look at it, but it's much faster.

So the important bit that I want is that bit of trying things out. I have this idea, I want to try it out, and then I can iterate back and improve on it. So that's what I think we're gaining.

And that's the essence of data analysis: the ability to do that feedback and that iteration.

Yeah, I was thinking about this during Rob's keynote because I think we saw a lot of data analysis there. Like, you look at a plot and you're like, “Oh, that point's weird. Like, what's going on there?” And I'm sure many of you are familiar with that experience where you can look at a plot and you're like, “Oh, that's weird. Now I need to write the filter command that's going to carve out that little bit of the data,” and then you spend like 20 minutes trying to get all the conditions exactly right.

And so to me, that's the kind of exciting bit about AI, where you can now start to do some of those things which you know you can express succinctly somehow, but it's just very hard to do so in the moment. I think that's where the excitement of AI is for me: facilitating those kind of operations, that curiosity about data without having to first learn all of this stuff that I think is really cool about the tidyverse, but a lot of other people don't. And it does add this kind of layer in between the data and your insights.

So to me, like, that is real. Data analysis at its heart is like curiosity. That curiosity does need to be tempered with skepticism because humans love to make stories up about randomness. And I think that's the really important part that statistics brings to the table, is that tempering: let's make sure we're not just telling a really exciting story about pure noise in our data. But my kind of hope for AI is it allows more people to experience that workflow, that flow, that really interesting diving into the data without having to learn to program first.

Really great answers, and I really find this—both of you talked a little bit about the process of having a lot of fun playing with your data, tempered by this sort of statistical skepticism and this idea. And Damion posed, I think, a very interesting question in the sort of preparation for this panel that I actually want to pose to you, Hadley, first, which is, the tidyverse I think makes it easy to do this iteration, but there's also errors and messages in the tidyverse that sort of gently nudge you away from getting, what is it, running away with your imagination maybe too far.

And so this question I thought was really great, which is: Does data still need to be tidy? Like, is the idea of tidy data still relevant when we have AI-driven data analysis?

Yeah, I've been thinking about this too. I think it's less relevant because whatever format, whatever crazy format your data is in, your AI can work with it. It will just write nested `for` loop after nested `for` loop to work in whatever structure you've got.

But there's two big downsides of that. First of all, when you look at that code, you can't really understand what the intent is. And I think for most data science code, that's really important because you can never tell—you can't assess if a data analysis is correct or not. All you can do is kind of look at the process and say, “Does this process seem reasonable?” And if you can't understand what the code did, you can't critique the process.

And then the other downside is just, if you've got to write all of these complicated transformations every time, you're going to be burning a lot of tokens, and that costs money. So I think it's still relevant, but maybe a little less relevant than it used to be.

Interesting. Damion, do you have any comment to add?

I'm glad you took on my cheeky question. I agree with that. I think tidiness is important because ultimately we want something we can interrogate and something we can check. So it's great that we can ingest untidy data, but we want it to be easily put into a neat format that we can then verify and audit.

So we still want tidiness at the heart of something. And sure, we can put it in, but ideally most of the workflow should be tidy. So it's very useful to have that as a foundation.

Yeah, I think this is a natural segue to these ideas of sort of quality in data analysis. And I'm curious, based on either your own experience doing data analysis with AI or stories you've heard of other people doing data analysis with AI, how do you think about assessing the quality of the outputs, the process? I mean, what do you even target the notion of quality at? I open this to maybe Hadley, if you want to go first.

Yeah, I don't really know. I think that's one of the reasons that it's very clear that AI has already transformed software engineering. And I think one of the reasons AI has been so impactful in software engineering is, first of all, you get to define what your objective is in software engineering. You get to say, “This is what I'm trying to do,” and then I can also write a function to figure out if I've actually done that or not. So you've got this nice kind of closed system where you define the problem, you can write a function that determines if you've solved that problem correctly, and then the AI can just kind of iterate until it does that.

You don't get to do that in data science. Like, we're doing data science because we're trying to uncover something that we don't know. Like, we're trying to uncover some capital-T truth about the world. And then there's no way to write a unit test to say, “Oh, you got the right p-value,” or, “Your estimate of the mean was correct.”

And even kind of worse than that, with software engineering, you're just allowed to try again and again and again until you get it right, but you're not allowed to do that with data science. You're allowed to torture the data until it confesses. So I think that is one of the reasons that I am moderately hopeful that humans still have a place, because those are all the things that we can still bring to the table, that thinking about: Why are we doing? What's the purpose of this analysis? And how do we kind of critique whether the process is correct or not?

Damion.

I like that example with software. I mean, that's a case where we can have automatic verification. And pure mathematics is another interesting example where we can do verified proofs. So there the machines can check themselves, so that checking is great.

But yeah, ultimately we need ways to check and easy ways and trusted ways that we can check. And in data science, in data analysis, ultimately humans will need to check things. So we need the outputs to be human readable and that we are confident that they're reliable.

So a minimal thing there is asking for reproducibility. So if we're doing a data analysis, imagine we didn't have AI, what would we want? Well, we'll end up with some kind of workflow or scripts documented with some validation in there. We still want that as the output, so that's the goal.

Maybe an AI tool helps us get there faster, but we still want to make clean workflows that are easy to understand, easy to communicate, easy to reproduce. So sort of mechanically that's a minimum for quality, and there's no excuse to not have that. And an AI tool can make those more easily, like putting in and reminding you, checking for reproducibility is great, and it can remind you to put in various software-like things.

But we can go beyond this. In data analysis, we've got various processes for trying to be rigorous and to validate and check things, so like not torturing the data. So for example, if we're doing a Bayesian analysis, there's prior and posterior predictive checks. There's various practices like this that an AI tool can help remind you of or by default set these up for you or nudge you to do it.

So I think we can use AI to help us create better practice workflows where we don't cut corners as much, partly because it's easier not to and partly because there's someone there nudging us, supporting us to, “Hey, you probably should check this thing,” or, “Put in a sensitivity analysis here.” So I think we can improve that quality and use AI to help us do that rather than use it to cut corners and churn out sloppy work.

Yeah, I like that idea of AI sort of nudging us to do the better thing, but it does bring up a conversation in Hadley's modern package development with AI workshop yesterday, of like, if you make a process too annoying, people won't do it.

And so I think what you're getting at, Damion, is like, well, AI could help us do safer data analysis, but I imagine if an AI agent is constantly prompting you like, “Why don't you think about this Bayesian thing? Why don't you think about this other thing?” And you're like, “But I really just want to do this analysis.” Where do you think the balance between safety and convenience lies in AI-assisted data analysis tooling or software as well? Maybe Hadley, you could speak a little bit to this because I think it relates also to design in the tidyverse as well.

Yeah, this kind of reminds me of one of my papers that I wrote. My favorite title is about practicing safe stats. Because I think statisticians have traditionally had this reputation of just telling people that they've done it wrong. And they basically advocate an abstinence-based approach to statistics, like you should only do statistics if you're in a committed long-term relationship with a statistician. But you see all your friends doing statistics and they're having a great time, so you try it out.

So I think it's better to advocate a harm reduction framework: how do you do statistics safely? And I think we see that now. Anyone can use Claude to fit sophisticated models without knowing what they're doing. And you can't just tell them, “Oh, you're wrong, I'm the expert here and only I can do this correctly.” That just doesn't work.

So I think it's always got to be mostly the carrot and a little bit of the stick, like showing them what they're going to do wrong and why, what are the big ideas to get right. And so I think that's one of the things that we as a community need to think about: what are the big ideas that we want people to understand so that even if another tool is taking care of a lot of the details, what are the things that people are thinking about?

And I think to me certainly one of those things is just going back to the raw data and looking at it and thinking about it and making sure you're not a million steps away from that. And that I think has always been the case, that it's always been easy to fool yourself that you're getting the results that you want because you're looking at some beautiful abstraction, some beautiful model that you just look at the line and you don't see all the noise. So I think, what are those big ideas? How do we encourage people to think about them? How do we make tools that support them and encourage them? I think that's still super important.

Yeah, Damion, maybe you could add, so Hadley of course has done a lot of this tool design, but as a practicing statistician who also teaches a lot of students and statisticians, what are some of the big ideas you think that we should be prioritizing in our maybe harm reduction framework?

Yes, sorry. I think carrots rather than sticks is a good principle. And even better than carrot is defaults. Like if we can build tools where the default is safe, then that's good.

So I'm just going to plug one of my big ideas that I'm working on—not my ideas, but the area I'm working on is anytime-valid inference. And this is the idea that you can have multiple looks at the data and collect more data if your p-value isn't good enough and do it in a way that's still statistically rigorous. So that sounds a bit of a free lunch, and maybe, maybe not. I mean, there are some costs along the way, but suppose you're doing some statistical analyses and you've only done stats 101 or not even, and you want to do some tests or confidence intervals. The default probably should be something like that where if you go and do something that you shouldn't do according to classical teaching, well, it's fine.

So if we can make methods like this where the default is safe in that way, maybe safe in a mathematical way or safe in some kind of software way, that's ideal because then there's no carrots or sticks, it's just the easy path forward. So I think as much as possible, setting up defaults that are safe is great. And I love your safe stats analogy. I stole that joke at a stats conference last year when I was giving a talk about anytime-valid inference, so yes, the audience loved that.

There's one other thing that I will say, where in the tidyverse we've spent so much time over the years trying to craft really careful error messages, and still 90% of the time humans never read them, but LLMs always read the error message, which I really appreciate.

Yeah, I think this is maybe also an opportunity, and this is something where, does good tooling still matter? To Hadley's point, I also really want it to matter that good statistical software design continues to matter as we have AI. And over lunch actually, Rob was saying, okay, maybe an LLM will still read this weird textbook. And that's a way of disseminating these sort of statistical good practices.

As we think about teaching students and helping them navigate safe statistics, how do you think the advent of AI and the way that students are now interacting with data or what they're able to do, how fast let's say they're able to drive straight out of the gate—do either of you, maybe I'll start with Damion, have thoughts about how we can support students to still develop these skills that most of us developed through just the pain of working with data now that they can drive really fast?

I guess it's a prompt for me to go into cranky uncle mode now. This is a great question. I take the conservative line here, which is I think students need to learn without AI first, just like when we teach mathematics, we don't unleash calculators on poor primary school kids. We get them to learn pen and paper, memorize times tables. That's the foundation they need to learn mathematics.

I think similarly with data science, they need to get the fundamental skills. At least I'm confident that if we teach that way, they will have a good base going forward so that when they do have power tools at their disposal, they'll be able to use it in a judicious way.

Is there a place for putting in AI in teaching really early? Maybe, but I wouldn't do it by letting them code with AI. I would want them to use it maybe as a personalized tutor where there's enough guardrails for it to ask you questions rather than give you answers. Because students need to go through the thinking to get that knowledge.

And if an AI tool will help prompt them to think, fantastic. If it's going to stop them from thinking, then that's dangerous. So I feel like I want to tread a very cautious line with how we introduce AI to students in the early stages.

So I want to point out one subtle assumption there before I pass on to Hadley, which is I think in your mind as a cranky uncle, you're thinking about students or the younger generation in a way that we have control over whether they're signing up to our statistics courses, like that we have a certain level of control over their environment. At Posit Conf earlier this year, there was a great keynote about, what if your VP of sales is just with their LLM snooping around in the data and you as a lowly data scientist, what are you supposed to do? You can't be like, “Hey, go back to school, start from the basics.” And so Hadley, I want to invite you also to answer this question, but maybe in the context where we don't have so much control over being the cranky uncle.

Yeah, to start, I just want to say I was really distracted by this vision of Rob forcing hundreds of agents just to read his books all the time. But I agree that I think we need to be thoughtful and cautious about how we introduce AI to students and younger people, but I think we also have to be cautious of this idea like, “I walked to school barefoot uphill both ways in the snow and therefore you should too.” And we don't need to force every future generation to recreate the steps that led to our understanding, and we can sometimes skip some of those steps.

I just can't believe that learning how to do long division by hand really has aided me in any part of my life, except for this kind of generic—it is really valuable to experience that kind of productive struggle, that productive friction, and experience the joy of overcoming that and the intellectual satisfaction of facing a tough problem and overcoming it.

I just think there's so many interesting real problems that we don't need to create fake problems for you to do. And when I was in high school, I loved to do all these mental math tricks, and I think those are kind of cool. I'm not very good with them anymore, but I can still, in America, add 15% or 20% to a bill in my head, and I do look askance at people who can't do that.

Is this still fading in and out? Oh, okay, it's just me, just my hearing. But is that really important to know how to do that, or is that just something that I think is valuable, and therefore I think everyone else should do this?

It also sort of makes me reflect on my brief time as an academic at Rice University and thinking about what was on the PhD qualifying exams. It really felt like every faculty member got to put in something on the qualifying exams, because if something that you really care about wasn't on the qualifying exams, that kind of implies that maybe you're not a real statistician.

I don't know, there's just a lot of our own personal identities tied up with what we know, and I think we need to be free to say, okay, some of this stuff I think is really cool and I think everyone should know this, but I also accept that most people don't care about this.

Yeah, I think it's a challenging thing to navigate, particularly as you're thinking about not just educating students, but other people, collaborators. As statisticians, we often are bridging what we know is good practice and pragmatic outcomes.

I'm going to hand over to audience questions in a moment, but one other thing: we've talked about data analysis, your own experiences thinking about data analysis. One other interesting question, I think—and maybe you've already answered a little bit of this with software design—but how do you think AI changes the relationship between people who build data tools, this software engineering perspective, and people who are using them or making requests of using them? How do we still have a vibrant ecosystem of people who have the statistical knowledge and also are building tools?

Yeah, I have no idea. And I've been thinking about this in the context of the tidyverse and how do we bring in new developers. But right now it feels like, what's the benefit in you asking your Claude to fix this issue versus me asking my Claude to fix this issue?

And if you ask your Claude to fix the issue and give me a pull request, I still have to review it really carefully because I don't know who you are. Maybe you're trying to slip in some malicious hack, and I have to review it really carefully. So actually it would have been way easier for me to just ask my Claude to do it.

And it's always been true that for the vast majority of issues, it's easier for me or one of my colleagues to make the fix, but we accept, yeah, we're going to work with people, because we understand it's a community effort. We don't have the time to do everything. It's valuable for us to spend our time nurturing the next generation.

But now the cost of producing code has maybe dropped tenfold. The economics of that have just changed fundamentally, in ways I don't like, and I don't really understand how we're going to bring back that sense of community. I don't believe in people doing make-work just to climb up the ranks, but it feels very, very different, and I don't think we have good solutions yet.

Okay, so that's a little bit of a depressing note to transition on. So actually I'm going to ask Damion another question. Also sort of ecosystem level: with data analysis, data science, there's the people, there's the tools, there's real-world applications or people who need statistics and data science to help them. How do you see AI affecting that ecosystem? What are some of the challenges that come to mind and maybe also opportunities in your mind?

So I coordinate our master's projects, as Cynthia mentioned earlier, and for most of them we get our students to work with real-world problems with various other organizations beyond Monash. And I was thinking about the sort of projects we've seen recently, and many of them don't really need or call on AI. A lot of them are straightforward, simple questions about, okay, let's make sense of the data we have as an organization, let's answer some simple questions.

And you can use AI to help speed up things like making plots and so forth, but you don't really need an AI tool—it's not fundamental to make this happen. And a lot of the important work is understanding and discussing with the stakeholder, so that hasn't changed. That still requires that human component.

So that's hopeful, I guess. And that's where we add value as human analysts. The AI tools help us be more effective. Maybe we can do more in a 12-week project, but we're still answering questions that are posed by humans about human concerns, and we understand and interpret those in a human-to-human way first. So I don't see that changing, other than I think that's going to be the bulk of how we continue and interact.

Much nicer. All right, let's hand over to the audience. I think there's a roving mic maybe. Yeah, please. Nick, you were very quick. I saw your hand first.

Thank you very much. I was wondering, how do you disseminate and share ideas? I feel like there's this sea of snappy slop sandwiches on LinkedIn, and I'm just finding search increasingly less useful to find stuff.

And then it feels like, do you ask Claude to find ideas, or how are you navigating staying on top of new things happening in R or, I don't know, people writing new packages and stuff? How do you navigate that space?

Yeah, I don't know really. And I feel like also on the other side of that, I don't know how to broadcast the stuff that I'm working on. It just feels like there's just so much more—even on my team, I think probably the pace of package releases has doubled. Okay, it did. Okay, it's not just in my head. Maybe you can share.

The pace of package releases has doubled. There's just more stuff. Everyone's producing more stuff, and everyone feels kind of less connected. And I don't really know what the answer is.

I've been toying with the idea that maybe now every blog post I do does need to have a one-minute slop video accompanying it. I think I've milked the Gen Z-ification of Gen Z slop-ification as much as I can for social media clout now, but people do seem to respond maybe a little bit differently with videos. And there is something, I think, about that discipline of, can you get all of the big ideas, can you get them into one minute clearly? That's maybe useful. It sort of feels like we're just moving into this TikTok-ification of everything, but I don't know.

Next question.

Thanks. I guess this is coming in the context of the presentations we saw just before this, where there was some expertise involved in being able to assess output, make sure it looks sensible, and that I feel comes from doing the work. It's not something that you really learn at university.

And Hadley, yesterday you said that you haven't hired a junior developer in three years, and I'm curious to hear from you: what would make you hire a junior developer? What would the role look like for you to actually think of taking on someone that doesn't know everything yet?

And then Damion, from your perspective with the industry program, have you seen a change in the kind of things that the students are learning when they do industry placements, or the kinds of things that companies are participating, what they're looking for from students?

Yeah, I'll say the first thing that you shouldn't do if you're looking for a job with me is send me a slop video of your CV, because that's started to happen, and it's pretty, pretty awful.

I mean, I think right now it just feels like the future is so uncertain that what we are looking for is people who are willing to try, willing to be really open-minded, try different things, explore, be really pushing their boundaries. And I think some of that is going to feel maybe a little kind of sloppy.

Like, you need to be sort of on the edges of your expertise, pushing those edges, and you can push those edges further and faster than you ever could before, but you still need to be owning that and really thinking about it and not just blindly typing in prompts to the AI and trusting its output. It’s that interaction and that thoughtfulness, and you’re doing things that previously it would have required an engineer of five years’ experience to spend six months on, but you have done this really cool experiment.

So I’ve talked a little bit about the projects and how a lot of it is essentially similar to before, but now we just have an AI assistant to help with things. I mean, there are a small number of projects where our partners, our hosts, specifically want to explore using an AI tool to do something or other. That’s a minority of projects, and that’s great, so that’s something that’s changed. But most projects aren’t like that; they are more traditional business analytics questions, if I may describe it that way.

And the students just have a tool available to them to speed up things or do things in a more polished way. So definitely we’re getting much more polished outputs from our students. The code is better quality, the reports are better quality, and at least they look better quality. There’s still a distribution of the actual quality, so assessing those means we can’t just rely on lots of spelling mistakes as a giveaway, although when I do see that, that means they’ve been especially sloppy.

But what’s going to happen in a few years? More partners ask for specifically AI-themed projects, maybe. I’m not sure. I imagine there’ll still be quite a big proportion of standard projects, if I may call it that, but we’ll see.

Thank you. Another question.

I have a question. So it’s kind of like an ecosystem-related question again. We generally think of diversity being good, like genetic diversity in a species helps it with survival and adaptability and stuff. And similarly, you’d probably think that diversity in coding approaches would also help survival and adaptability, and it’s healthy for the academic field.

I was just wondering, if we all start coding with AI, do you ever wonder if we’ll lose some of this diversity in approach and code and what that would mean for the long-term survivability of the R ecosystem?

I mean, in some ways I am anti-diversity, right? I’m like, there’s one way to tidy your data and that’s it. And I’m pro coding styles and I believe in best practices and that there may be one right way to do things. And so I think that has its pros and cons, obviously, but at least historically I think there’s been too much diversity of coding and we’ve been better off trying to have more of a common dialect that is mutually comprehensible to us.

I think that may be changing just because AI is just such a strong attractor to the defaults, and I think you see that in graphic design and website design and just everyone writing, and it just starts to feel very bland and uninteresting. And the way that you stand out is to be different.

And despite what Damion said about typos, I think now typos are almost a sign that it’s handcrafted. I recently organized an event and invited people, and the first round of invites went out and a lot of people were like, “Is this really from you?” So the second round I deliberately added typos and said, “This is really not from AI, here’s a typo to prove it.”

So I think one of the big challenges for AI is it kind of erodes the heuristics we’ve traditionally used for authenticity and effort. So now you can produce something that looks very polished, but it took you very little time. If someone gave you a 40-page report, it might have been god-awful to read, but you knew they put a lot of time into it. Now it’s easier to produce a 40-page report than it is to produce a three-page report.

So I don’t know if that answers your question.

But I think that’s a great perspective. I like the analogy to genetics, not least because I worked a lot in genetics in the past. I think it’s worth thinking deeply about it, and my guess is it’s not coding itself that needs diversity for us. I’m happy to leave that to the computer scientists. They need to make sure that they have enough creativity and diversity in thinking about the design of programming languages and so forth.

We need creativity in the data analysis processes, the data analysis methods, visualization methods, but not necessarily the coding itself. Maybe have these things in mind anyway, so yeah, I think we still want to exercise our creativity, not just go with defaults, but it depends. If we just need a quick and dirty analysis for something that’s not too important, defaults will do. If it’s our main project, if it’s our PhD project, we want to deeply think about it and push the envelope and explore and add diversity into that ecosystem.

So I think we should be adding diversity for the things that matter the most to extend our craft, even if it’s in an artistic sense of designing our slides better. But more importantly, for our discipline to thrive, we don’t want to just offload that to the default AI, whatever the default AI likes to do at any point in time.

Okay, other questions.

Hi, team. My question is, we’re often told not to put sensitive information in AI and not read our emails and facial recognition patterns, and we have all these trends going on Instagram and everywhere, but yet we see top institutions across the world, financial institutions, use AI every day in their job, and they’ve rolled it all out to our analysts, data scientists, and statisticians.

How do we feel safe with our data? Obviously, they tell us that it’s safe and there are third-party rules, but how do you feel safe and when do we draw that line and be like, “Okay, now I want to use AI to leverage my productivity,” but are we going to forget all the ethical ways of using data practices?

Well, I have control over what I do with data, but I don’t have control over what others do with my data. So I feel like I’m a bit powerless, or maybe we collectively are at the moment, especially if there’s a tendency for people to not follow best practices or the law even. So yeah, I don’t have a good solution other than trying to get some regulations, set good culture. That’s the best I can offer at this point.

Oh, and being very careful about what you share and the risk of that going elsewhere.

Yeah, I think I’d go even further and more depressing than that. I don’t know, I kind of almost don’t care about data privacy because I just assume they already have all your data. There’s no point worrying about it. There’s nothing you can do about it. They have all your data. It’s all on the cloud.

And I think even that’s what we’re seeing with larger organizations. I think there is some trust, but most large enterprises, all of their data already lives in Databricks or Snowflake or AWS or Azure, and so sending it to their LLMs, that’s not really exposing your data to any more risk than it was already at.

So, yeah, I don’t know. I wish there was more sort of data sovereignty and legislation around data privacy, but there’s just right now so many forces against that. So many people believe that if they just get that little bit more data, it’s going to be worth even more money, and there’s not much you can do about it.

So, yeah, okay, let’s not end there. I think we have one more audience question, I believe.

Yeah, thank you. I thought it was interesting you said that humans don’t read their error messages, but the LLMs always do. So I was wondering whether that has changed the way you write error messages to cater to the LLMs, and also if maybe we should have some kind of agent mode detection to emit different error messages.

Yeah, we’ve started to do that a little bit, but I think mostly the principles are the same. You want to say what went wrong, why do we think it went wrong, try not to give you any red herrings that lead you down the wrong path, and if we know what you should have done instead, tell you that. So I think most of those principles are the same. The only thing that changes for LLMs is maybe the way that we present that so we can do that a little bit more token efficiently or in a way that the LLM is less confused by.

I think that’s a lovely place to end in terms of opportunities for things that we can still do as humans in the age of AI and data analysis. I love this idea of what are the core ideas, the sort of statistical discipline that we still want to be disseminating, teaching to students, having show up in our error messages, this aspect of good data preparation, exploration, storytelling. I think these very human aspects of data analysis hopefully will continue on.

I'd like to take this chance to thank Damian and Hadley for your very interesting insights and the audience questions. We'll all be around during the break and happy to continue chatting. Thank you very much.

Oh yes, sorry, I just have one small piece of personal promotion that I'd like to do. I'm running some studies on EDA and AI, how experts do EDA with AI. If you'd like to volunteer some time to chat to me, I promise I'm fun to chat to.

You can scan this QR code to sign up to do some platform study, so you'll do an AI task, but also if you're just generally interested in sharing opinions on EDA and AI, come and chat to me. Thank you.

Okay, thank you all very much.
