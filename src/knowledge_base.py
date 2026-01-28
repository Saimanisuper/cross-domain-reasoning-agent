"""
This file acts as the 'Brain' of our system.
It contains 10 highly nuanced, industry-proven questions and the 
specialized expert debates associated with each.

NO AI MODELS ARE USED HER - ALL KNOWLEDGE IS HUMAN-CURATED.
"""

DEBATES = {
    "Should our company invest in building proprietary LLMs from scratch, or rely on specialized third-party APIs for our core services?": {
        "participants": ["Engineering Agent", "Business Agent", "Legal Agent"],
        "analysis": [
            {
                "agent": "Engineering Agent",
                "claim": "Building from scratch requires specialized H100 GPU clusters and rare talent that we currently lack.",
                "evidence": "Data residency is easier to control in-house, but the technical debt of training a model is massive.",
                "risk": "High"
            },
            {
                "agent": "Business Agent",
                "claim": "Third-party APIs provide a speed-to-market advantage that outweighs the cost of GPU procurement.",
                "evidence": "Vendor lock-in is a secondary concern compared to our competitors launching AI features 6 months ahead of us.",
                "risk": "Medium"
            },
            {
                "agent": "Legal Agent",
                "claim": "Specialized APIs pose a 'Data Leakage' risk where our proprietary code snippets might train future public models.",
                "evidence": "Standard Terms of Service for common APIs often include nebulous clauses about internal data usage.",
                "risk": "Medium"
            }
        ],
        "debate": [
            {
                "from": "Legal Agent",
                "to": "Business Agent",
                "challenge": "Speed-to-market doesn't matter if we lose our IP to the cloud provider.",
                "reason": "Once our internal secrets are processed by an external black-box model, we lose legal control over that information."
            },
            {
                "from": "Business Agent",
                "to": "Legal Agent",
                "challenge": "We can mitigate risk with Enterprise Private Cloud agreements.",
                "reason": "Major providers now offer 'zero-retention' APIs that satisfy most corporate counsel requirements."
            }
        ],
        "synthesis": {
            "outcome": "CONDITIONAL APPROVAL OF THIRD-PARTY APIs",
            "rationale": "The speed and cost advantages are too great to ignore, but only if the legal department approves a Private Instance agreement.",
            "confidence": 0.85,
            "conditions": ["Sign a Zero-Retention agreement", "Encrypt data before sending to API"]
        }
    },

    "Will the role of 'Software Engineer' exist in 2035, or will it be replaced by 'System Orchestrators' who manage AI-generated codebases?": {
        "participants": ["Engineering Agent", "Ethics Agent", "Business Agent"],
        "analysis": [
            {
                "agent": "Engineering Agent",
                "claim": "Coding syntax will become a secondary skill; understanding system architecture will be paramount.",
                "evidence": "The bottleneck is already shifting from writing lines of code to verifying the logic of generated modules.",
                "risk": "Low"
            },
            {
                "agent": "Ethics Agent",
                "claim": "The transition risks creating a 'Verification Gap' where humans lose the ability to spot subtle AI bugs.",
                "evidence": "If we stop teaching junior engineers how to write code from scratch, we lose our future expert auditors.",
                "risk": "High"
            },
            {
                "agent": "Business Agent",
                "claim": "This shift will 10x developer productivity, requiring fewer, more senior 'orchestrators'.",
                "evidence": "Companies that embrace AI-first development see a 40% reduction in time-to-deployment.",
                "risk": "Medium"
            }
        ],
        "debate": [
            {
                "from": "Engineering Agent",
                "to": "Ethics Agent",
                "challenge": "We don't need to write code to understand it; we need to focus on high-level logic and security.",
                "reason": "Mechanized coding is just the next layer of abstraction, like moving from Assembly to Python."
            }
        ],
        "synthesis": {
            "outcome": "THE ROLES WILL MERGE",
            "rationale": "The title will remain, but the day-to-day work will shift entirely toward oversight, security, and integration.",
            "confidence": 0.90,
            "conditions": ["Mandatory AI Auditing training", "Focus on senior-level architectural skills"]
        }
    },

    "Should the tech industry establish a global open-source standard for Brain-Computer Interfaces (BCI) before they reach mainstream consumer markets?": {
        "participants": ["Legal Agent", "Ethics Agent", "Engineering Agent"],
        "analysis": [
            {
                "agent": "Legal Agent",
                "claim": "Without a standard, we will face a fragmented regulatory nightmare involving biological data.",
                "evidence": "Neurological data is the ultimate 'Personal Identifiable Information' and needs specific legal protections.",
                "risk": "High"
            },
            {
                "agent": "Ethics Agent",
                "claim": "Closed-source BCI standards could allow companies to 'own' human thought patterns or block access to health tech.",
                "evidence": "Historically, closed standards in medical devices have led to high costs and limited patient autonomy.",
                "risk": "High"
            },
            {
                "agent": "Engineering Agent",
                "claim": "Premature standardization could stifle innovation in a field that isn't yet technically mature.",
                "evidence": "We are still figuring out signal-to-noise ratios; locking in a standard today would be like standardizing the web in 1980.",
                "risk": "Medium"
            }
        ],
        "debate": [
            {
                "from": "Engineering Agent",
                "to": "Ethics Agent",
                "challenge": "Open-sourcing everything now might slow down the R&D needed to make the tech safe.",
                "reason": "Complex hardware cycles require return on investment that open-source doesn't always provide early on."
            }
        ],
        "synthesis": {
            "outcome": "DELAY STANDARD, ESTABLISH ETHICAL PROTOCOLS",
            "rationale": "It's too early for technical standards, but we must establish 'Neural Rights' laws before consumer devices ship.",
            "confidence": 0.75,
            "conditions": ["Define 'Neural Privacy' laws", "Encourage industry-wide safety collaboration"]
        }
    },

    "Is the 'Store Now, Decrypt Later' risk significant enough to mandate that all financial tech stacks switch to post-quantum encryption today?": {
        "participants": ["Engineering Agent", "Business Agent", "Legal Agent"],
        "analysis": [
            {
                "agent": "Engineering Agent",
                "claim": "Modern encryption like RSA-2048 will be trivial for quantum computers in 10-15 years.",
                "evidence": "NIST has already released post-quantum algorithms; the tech is ready, but the migration is painful.",
                "risk": "High"
            },
            {
                "agent": "Business Agent",
                "claim": "The cost of migrating every financial database today would be in the billions of dollars.",
                "evidence": "Q-Day (Quantum Day) is speculative; spending our entire security budget on a 15-year risk is hard to justify.",
                "risk": "Medium"
            },
            {
                "agent": "Legal Agent",
                "claim": "Regulators will eventually mandate this, and late-movers will face massive liability for historical data breaches.",
                "evidence": "Fiduciary duty requires protecting long-term assets, which includes 20-year financial records.",
                "risk": "Medium"
            }
        ],
        "debate": [
            {
                "from": "Business Agent",
                "to": "Engineering Agent",
                "challenge": "Why spend today when better migration tools will exist in 5 years?",
                "reason": "Premature optimization on this scale could bankrupt smaller fintech firms."
            }
        ],
        "synthesis": {
            "outcome": "IMPLEMENT HYBRID ENCRYPTION",
            "rationale": "Use current standards combined with a post-quantum layer for highly sensitive long-term data only.",
            "confidence": 0.80,
            "conditions": ["Migrate PII first", "Phase the full transition over 5 years"]
        }
    },

    "Should we authorize autonomous AI agents to manage corporate budgets and handle high-value B2B vendor negotiations without human approval?": {
        "participants": ["Business Agent", "Legal Agent", "Ethics Agent"],
        "analysis": [
            {
                "agent": "Business Agent",
                "claim": "Agents can analyze thousands of vendor quotes and negotiate based on micro-shifts in market data.",
                "evidence": "Humans are biased and slow; algorithmic negotiation has already proven effective in high-frequency trading.",
                "risk": "Low"
            },
            {
                "agent": "Legal Agent",
                "claim": "Who is liable if an agent 'accidentally' agrees to a contract that violates anti-trust laws or corporate policy?",
                "evidence": "A machine cannot 'intend' to break a law, but the corporation is still responsible for its output.",
                "risk": "High"
            },
            {
                "agent": "Ethics Agent",
                "claim": "Removing humans from high-value negotiations erodes trust and long-term business relationships.",
                "evidence": "Business is about partnerships; a cold, algorithmic interaction can destroy decade-long rapport.",
                "risk": "Medium"
            }
        ],
        "debate": [
            {
                "from": "Business Agent",
                "to": "Ethics Agent",
                "challenge": "Efficiency and cost-saving are more ethical towards shareholders than keeping 'human rapport'.",
                "reason": "A 5% savings across all vendors could save thousands of jobs during a downturn."
            }
        ],
        "synthesis": {
            "outcome": "LIMITED AUTONOMY",
            "rationale": "Allow agents to handle low-value contracts (e.g., <$50k), but require 'human-in-the-loop' for strategic partnerships.",
            "confidence": 0.88,
            "conditions": ["Strict spending caps for agents", "Weekly human audit of auto-contracts"]
        }
    },

    "In the era of smart cities, should edge-computing devices be legally required to purge all biometric metadata every 60 minutes?": {
        "participants": ["Legal Agent", "Engineering Agent", "Ethics Agent"],
        "analysis": [
            {
                "agent": "Legal Agent",
                "claim": "Permanent biometric storage is a honeypot for hackers and state surveillance.",
                "evidence": "GDPR's 'Data Minimization' principle supports purging data as soon as the immediate purpose is served.",
                "risk": "High"
            },
            {
                "agent": "Engineering Agent",
                "claim": "Purging too frequently breaks 'Continuity of Tracking' needed for traffic safety and crowd management.",
                "evidence": "If a camera 'forgets' a car's unique ID every hour, we can't track long-term urban flow or investigate crimes.",
                "risk": "Medium"
            },
            {
                "agent": "Ethics Agent",
                "claim": "Consistent tracking without purging creates a 'Digital Panopticon' where movement is never private.",
                "evidence": "Anonymity in public spaces is a core part of a free society and must be protected by technical constraints.",
                "risk": "High"
            }
        ],
        "debate": [
            {
                "from": "Engineering Agent",
                "to": "Legal Agent",
                "challenge": "Crime prevention needs retrospective analysis that short purge cycles would destroy.",
                "reason": "If an incident is reported after 90 minutes, the evidence is already gone."
            }
        ],
        "synthesis": {
            "outcome": "VARY PURGE BY DATA TYPE",
            "rationale": "Purge high-risk biometrics (faces) quickly, but keep aggregated/anonymous flow data for 24 hours.",
            "confidence": 0.82,
            "conditions": ["Mandatory anonymization at the edge", "Clear public disclosure of purge schedules"]
        }
    },

    "Should a mature tech company halt all new feature development for 12 months to rewrite its legacy C++ infrastructure in a memory-safe language like Rust?": {
        "participants": ["Engineering Agent", "Business Agent"],
        "analysis": [
            {
                "agent": "Engineering Agent",
                "claim": "70% of security vulnerabilities are memory-safety issues; Rust eliminates these by design.",
                "evidence": "Microsoft and Google have both confirmed that memory safety is the leading cause of critical bugs in their legacy code.",
                "risk": "Medium"
            },
            {
                "agent": "Business Agent",
                "claim": "A one-year feature halt is a gift to our competitors and would crush our stock price.",
                "evidence": "Markets value growth; a 'clean stack' doesn't look as good on a quarterly report as 10 new features.",
                "risk": "High"
            }
        ],
        "debate": [
            {
                "from": "Engineering Agent",
                "to": "Business Agent",
                "challenge": "A massive zero-day exploit in our legacy code would cost us more in brand value than a year of features.",
                "reason": "We are currently building on a foundation of sand; eventually, it will collapse."
            }
        ],
        "synthesis": {
            "outcome": "PHASED MIGRATION (NO HALT)",
            "rationale": "Halt feature growth in high-risk modules only; rewrite specific core services while maintaining other feature tracks.",
            "confidence": 0.95,
            "conditions": ["Identify 'Toxic' code first", "All new services must be in Rust"]
        }
    },

    "Should recommendation engine designers be held legally person-liable if their algorithms promote content that leads to verified societal radicalization?": {
        "participants": ["Legal Agent", "Ethics Agent", "Business Agent"],
        "analysis": [
            {
                "agent": "Legal Agent",
                "claim": "Section 230 currently protects developers, but this immunity can't last as algorithms move from 'hosting' to 'curating'.",
                "evidence": "Liability usually follows the party that creates the harm; if the algorithm prioritizes anger, the designer is part of the chain.",
                "risk": "High"
            },
            {
                "agent": "Ethics Agent",
                "claim": "Individual engineers shouldn't be scapegoats for corporate decisions that prioritize engagment over safety.",
                "evidence": "Systemic problems require corporate liability, not personal targets on developers who followed orders.",
                "risk": "Medium"
            },
            {
                "agent": "Business Agent",
                "claim": "Fear of liability will cripple algorithmic research and make our tools less useful.",
                "evidence": "Personal liability would lead to massive 'Safety Over-correction' where even benign content is suppressed.",
                "risk": "High"
            }
        ],
        "debate": [
            {
                "from": "Legal Agent",
                "to": "Ethics Agent",
                "challenge": "If a structural engineer's building collapses due to poor design, they are liable. Why is code different?",
                "reason": "Software impact is now at the scale of civil engineering; it's time for professional accountability."
            }
        ],
        "synthesis": {
            "outcome": "CORPORATE ACCOUNTABILITY WITH CERTIFICATION",
            "rationale": "Engineers must be certified and follow a standard code of ethics, while legal liability remains with the entity.",
            "confidence": 0.70,
            "conditions": ["Algorithm impact audits", "Professional certification for AI designers"]
        }
    },

    "Should data centers be banned from operating in regions where the energy grid is not at least 80% carbon-neutral by 2030?": {
        "participants": ["Engineering Agent", "Business Agent", "Ethics Agent"],
        "analysis": [
            {
                "agent": "Engineering Agent",
                "claim": "Moving data centers is technically difficult; latency requirements often dictate where they MUST be.",
                "evidence": "You can't have low-latency gaming or finance in New York if the data center is in the middle of a windy desert.",
                "risk": "Medium"
            },
            {
                "agent": "Business Agent",
                "claim": "This would force a massive exodus from key markets, creating a 'Digital Divide' between green and non-green states.",
                "evidence": "Developing regions with coal-heavy grids would be excluded from the digital economy by this regulation.",
                "risk": "High"
            },
            {
                "agent": "Ethics Agent",
                "claim": "Climate change is an existential threat that overrides the 'latency needs' of high-speed trading.",
                "evidence": "The tech industry's carbon footprint is growing exponentially; voluntary targets aren't working.",
                "risk": "Low"
            }
        ],
        "debate": [
            {
                "from": "Business Agent",
                "to": "Ethics Agent",
                "challenge": "If you ban centers in the Global South, you're ethically condemning them to lower economic growth.",
                "reason": "Digital infrastructure is a prerequisite for modern poverty reduction."
            }
        ],
        "synthesis": {
            "outcome": "CONDITIONAL PERMITS WITH CARBON OFFSETS",
            "rationale": "Allow data centers anywhere, but mandate that they pay 3x the local energy rates to fund green grid transitions in that exact region.",
            "confidence": 0.88,
            "conditions": ["Local green investment tax", "Mandatory efficiency (PUE) targets"]
        }
    },

    "Is the congestion of Low Earth Orbit (LEO) with thousands of satellites an acceptable price to pay for universal, high-speed global connectivity?": {
        "participants": ["Engineering Agent", "Ethics Agent", "Legal Agent"],
        "analysis": [
            {
                "agent": "Engineering Agent",
                "claim": "LEO satellites are the only way to bridge the digital divide for the 2.5 billion unconnected people.",
                "evidence": "Fiber-optic cables across remote mountains and oceans are physically and economically impossible.",
                "risk": "Low"
            },
            {
                "agent": "Ethics Agent",
                "claim": "We are 'colonizing' the night sky for profit, affecting astronomy and the shared heritage of humanity.",
                "evidence": "Light pollution from satellite constellations has already ruined deep-space observations for research.",
                "risk": "Medium"
            },
            {
                "agent": "Legal Agent",
                "claim": "The 'Kessler Syndrome' (collision cascade) remains a high risk with no international cleanup mechanism.",
                "evidence": "If one collision happens, it could create enough debris to block access to space for a century.",
                "risk": "High"
            }
        ],
        "debate": [
            {
                "from": "Engineering Agent",
                "to": "Legal Agent",
                "challenge": "Modern satellites have automated de-orbiting tech to prevent the Kessler risk.",
                "reason": "The technology to safely de-orbit is now a standard part of the LEO launch cycle."
            }
        ],
        "synthesis": {
            "outcome": "APPROVE WITH ORBITAL TAX",
            "rationale": "The benefit of global connectivity is massive, but companies must pay into a 'Space Junk Removal' fund for every satellite launched.",
            "confidence": 0.84,
            "conditions": ["Mandatory collision-avoidance", "Contribution to international space cleanup"]
        }
    }
}
