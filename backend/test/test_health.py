from app.services.health_service import analyze_meeting

sample_text = """
Good morning everyone. Thanks for joining on short notice.
Today’s meeting is mainly focused on the infrastructure instability,
the delayed enterprise rollout, customer escalation reports, and the
security concerns raised by the compliance team last night.

Before we begin, I want to acknowledge that the engineering team has
been under a tremendous amount of pressure for the last several weeks.
We’ve had repeated late-night deployments, multiple rollback attempts,
and increasing production incidents that are affecting both morale and
delivery timelines. Leadership is aware of the stress levels, but we
also need a realistic recovery plan before next quarter.

Starting with backend infrastructure updates, the authentication service
continues to experience intermittent failures under high concurrency.
During yesterday’s load testing session, CPU utilization spiked beyond
eighty-five percent and several authentication requests timed out
completely. The DevOps team attempted horizontal scaling fixes, but the
database connection pool saturation issue still remains unresolved.

Michael mentioned earlier that the root problem may actually be related
to the legacy session management layer that was never redesigned after
the original MVP launch. Several engineers agreed that technical debt is
starting to impact system reliability in ways that are becoming difficult
to predict. There was visible frustration during the discussion because
many team members had previously raised these concerns months ago, but
the refactoring work was postponed repeatedly due to aggressive product
deadlines.

The frontend team provided a separate update regarding dashboard latency.
Although the UI redesign received positive feedback from beta customers,
performance metrics showed significant rendering delays during real-time
analytics updates. Sarah explained that some optimization work had to be
skipped because the design and engineering teams were operating under
compressed sprint cycles. This caused tension between product management
and frontend engineering because both groups interpreted priorities very
differently.

At one point during the conversation, the discussion became noticeably
heated when leadership requested confirmation that the investor demo
scheduled for next Thursday would proceed without delays. Several senior
engineers expressed concern that the platform was not stable enough for
a live demonstration involving enterprise clients. One engineer openly
stated that forcing deployment under the current conditions could create
serious security and reliability risks.

The security team then shared additional findings from the overnight
audit review. A recently introduced API endpoint was found exposing
sensitive metadata without proper authorization checks. While no active
breach was detected, the vulnerability severity was classified as high
risk internally. This immediately shifted the mood of the meeting from
general frustration to visible concern and urgency.

The compliance manager emphasized that if the issue had been discovered
externally rather than internally, the company could have faced serious
reputational consequences with enterprise customers. Some team members
became defensive during this discussion, particularly because previous
security review recommendations had not been fully implemented due to
resource limitations and competing roadmap priorities.

Meanwhile, the customer success team reported increasing frustration
from enterprise clients regarding delayed onboarding timelines and
unresolved support tickets. One customer threatened to pause contract
renewal discussions unless performance issues improved within the next
two weeks. This created additional pressure on leadership because the
sales pipeline for the upcoming quarter heavily depends on retaining
those enterprise accounts.

Financial constraints also became part of the conversation. Leadership
explained that hiring freezes and budget restrictions were limiting the
company’s ability to expand infrastructure and engineering headcount.
Some employees reacted negatively to this update because they felt the
current workload was already unsustainable. One team lead mentioned that
burnout indicators were becoming increasingly visible, including lower
engagement during standups, delayed pull request reviews, and reduced
cross-team collaboration.

Despite the tension, there were also constructive moments throughout the
meeting. The machine learning team demonstrated early prototypes for the
new conversational analytics engine, which received enthusiastic feedback
from several departments. The AI-generated meeting insights and anomaly
detection capabilities were viewed as a major differentiator compared to
competitors in the market.

The data science team also shared encouraging benchmark results showing
significant improvements in transcription accuracy and emotion detection
performance after recent model upgrades. Leadership responded positively
to these updates and acknowledged that the platform still has strong
long-term potential if operational stability can be improved.

Toward the later half of the meeting, the tone gradually shifted from
blame and frustration toward problem-solving and prioritization. Teams
began discussing concrete mitigation plans, including temporary feature
freezes, mandatory security reviews before deployment approvals, improved
incident communication procedures, and more realistic sprint planning.

A proposal was introduced to separate critical infrastructure work from
customer-facing feature development for at least two release cycles.
Although product leadership initially resisted the idea because of market
pressure, most engineering managers strongly supported the proposal and
argued that continued instability would ultimately damage customer trust
far more than delayed feature releases.

The HR representative also encouraged leadership to address employee
well-being more proactively. Concerns were raised regarding repeated
weekend work expectations, reduced vacation utilization, and increasing
stress levels across engineering teams. Several employees privately
reported feeling mentally exhausted and emotionally disconnected from
their work responsibilities.

As the meeting approached its conclusion, the executive team agreed to
restructure priorities for the next sprint. Stability, reliability, and
security remediation will now take precedence over aggressive feature
expansion. Additional monitoring systems will be implemented, deployment
approval requirements will become stricter, and leadership committed to
weekly transparency updates regarding infrastructure health metrics.

Although the meeting began with frustration, uncertainty, and tension,
the final discussions were noticeably more collaborative and solution-
oriented. Several participants expressed cautious optimism that with
better coordination, more realistic deadlines, and stronger technical
ownership, the organization could recover from the current operational
challenges and regain momentum over the coming months.
"""

result = analyze_meeting(sample_text)

print("\nMEETING ANALYSIS:\n")

print(result)