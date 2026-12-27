"""Rebuild the v1.0 design paper without overwriting the released copy."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent
(ROOT/"build").mkdir(exist_ok=True)
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
for k,f in [('r','DejaVuSans'),('b','DejaVuSans-Bold')]:fm.registerFont(TTFont(k,str(ROOT/'fonts'/(f+'.ttf'))))
import os
from datetime import datetime, timezone
os.environ["SOURCE_DATE_EPOCH"] = str(int(datetime(2026,12,27,tzinfo=timezone.utc).timestamp()))
c=Canvas(str(ROOT/'build'/'Adaptive_Golf_Eyewear_v1.0.pdf'),invariant=1,pagesize=(595,842))
c.setTitle('Adaptive Golf Eyewear: Four Questions on Every Hole v1.0');c.setAuthor('Won Shik Paik')
c.setCreator("Won Shik Paik | ReportLab")
c.setKeywords("golf, eyewear, ball tracking, distance, augmented reality, ball recovery")
ink='#163545';green='#006957';mut='#486371';pale='#E5F3ED';white='#FFFFFF'
def box(x,y,w,h,col):
 c.setFillColor(HexColor(col));c.rect(x,842-y-h,w,h,fill=1,stroke=0)
def t(x,y,s,z=10,f='r',col=ink):
 assert fm.stringWidth(s,f,z)+x<591,s
 c.setFillColor(HexColor(col));c.setFont(f,z);c.drawString(x,842-y,s)
def wrap(x,y,w,s,z=10.4,ld=14.8,col=ink):
 for l in simpleSplit(s,'r',z,w):t(x,y,l,z,'r',col);y+=ld
 return y
def start(i,name,title,sub):
 global y
 if i>1: print(i-1,y);assert y<805;c.showPage()
 c.bookmarkPage(str(i))
 c.addOutlineEntry(name.split("    /")[0]+"  |  "+title,str(i))
 box(0,0,595,7,green);t(43,39,'GOLF   /   WEARABLE SYSTEMS                                     DESIGN PAPER       •     1.0',9,'b',mut)
 t(43,80,name,10,'b',green);t(43,117,title,25,'b')
 y=wrap(43,144,508,sub,12,18,mut)+15
 box(43,795,509,1,pale);t(43,816,'WON SHIK PAIK     /     27 DECEMBER 2026',8,'b',mut);t(492,816,'%02d   /   21'%i,9,'b',green)
def sec(a,s):
 global y
 t(43,y,a,13,'b',green);y=wrap(43,y+21,507,s)+12
def band(a,s):
 global y
 h=len(simpleSplit(s,'r',10.4,475))*15+45;box(43,y-9,509,h,pale);t(59,y+11,a,10,'b',green);wrap(59,y+32,475,s,10.4);y+=h+14


import json
refs=json.loads((ROOT/'references.json').read_text(encoding='utf-8'))
c.setSubject('Engineering design and synthetic verification, 27 December 2026')
start(1,'ENGINEERING DESIGN PAPER    /    VERSION 1.0','Adaptive Golf Eyewear','Four Questions on Every Hole')
t(43,187,'Won Shik Paik',15,'b',green)
t(43,209,'Independent Researcher, New Zealand     •     27 December 2026',10,'r',mut)
y=252
sec('Abstract','A golfer who loses sight of a shot needs to decide where to look and how far the next shot will be. These decisions require different levels of evidence. We propose a wearable interface that keeps the predicted search area separate from the position of the ball identified by the player. One shot record links distance to the target, carry and total distance, a flight trace with replay, and recovery guidance.')
y=wrap(43,y,507,'We compare the design with product documentation, patent publications and experimental studies. A Python example tests horizontal geometry with synthetic coordinates. For a pin 320 m ahead and a ball 180 m forward and 20 m to the side, the shot displacement is 181.1 m and the remaining distance is 141.4 m. Six software tests pass. These results cover arithmetic and record handling only. No wearable prototype or field trial has yet established tracking accuracy, search time or player benefit.')+16
band('RESEARCH QUESTION','With the same sensor inputs, can a single shot record reduce phone checks between strokes without increasing mistaken ball confirmations or incorrect distances?')
sec('Keywords','Golf eyewear, shot tracking, augmented reality, carry distance, ball recovery, positional uncertainty, wearable interfaces')
sec('Paper guide','Sections 1–3 define the question, related work and method. Sections 4–5 specify the design. Sections 6–8 present the software results, limitations and research priorities. The annotated references link to each source.')
start(2,'1    INTRODUCTION    /    AMATEUR PLAY','Four questions on every hole','Adaptive golf eyewear for remaining distance, shot distance, flight tracking and ball search')
box(43,181,509,132,ink)
t(58,202,'FIGURE 1    /    ONE SHOT       BEFORE, DURING AND AFTER IMPACT',9,'b',white)
c.setStrokeColor(HexColor('#789B96'));c.setLineWidth(1);c.line(66,566,528,566)
c.setStrokeColor(HexColor('#8CE4C3'));c.setLineWidth(2.4);c.bezier(70,566,122,626,191,635,243,614)
c.setStrokeColor(HexColor('#FFD17D'));c.setDash(5,4);c.bezier(243,614,281,599,300,581,314,566);c.setDash()
c.ellipse(302,557,373,575,stroke=1,fill=0)
c.setStrokeColor(white);c.line(489,566,489,620);box(489,222,23,12,'#FFD17D')
for x in [70,342]:
 c.setFillColor(white);c.circle(x,566,3.5,fill=1,stroke=0)
for x,a in [(57,'Start'),(119,'Tracked flight'),(270,'Search area'),(391,'Next distance'),(504,'Pin')]:t(x,298,a,8.8,'b',white)
y=343
for i,(a,b) in enumerate([
('How far is left?','Speak one distance. Name the pin only when its position is current and reliable. Otherwise name the green centre.'),
('How far did I hit it?','Give carry to first landing when supported. Report total distance to the ball at rest after the golfer locates it.'),
('Where did it fly?','Trace the observed flight as the player looks up. Distinguish predictions from observations and offer a replay.'),
('Where is my ball?','Guide the search towards likely resting areas. Confirm the ball, save the endpoint and update the next distance.')]):
 box(43,y,509,62,pale if i%2==0 else '#F0F5F6')
 t(55,y+24,'0'+str(i+1),11,'b',green);t(81,y+24,a,10.4,'b')
 wrap(250,y+17,289,b,9.5,13);y+=67
y+=23
sec('Design hypothesis','Amateur golfers may spend less time looking at a phone if one shot record carries these four answers from the tee to the next stroke. Present only the answer relevant now. Keep the display clear during the swing and leave club advice off by default.')
sec('Scope and status','Version 1.0 is a defensive technical disclosure. The four functions define the full design. The entry model supports a subset. Illustrations and numbers are examples. Accuracy, cost and player benefit remain untested.')
start(3,'2.1    RELATED WORK    /    EQUIPMENT AND ADVICE','What already exists?','Manufacturer descriptions and patent publications overlap with several features proposed here. See the annotated sources on pages 18–21.')
for a,s in [
('Spoken yardages and advice  [1, 2]','18Birdies documents green distances through Meta glasses. Arccos describes voice delivery of personalised advice and weather adjustments. A spoken club recommendation alone is a weak basis for distinguishing the design.'),
('Looking down and playing offline  [3–5]','BirdiLens describes a display that sleeps when the wearer looks down and wakes when the head rises. MILESEEY advertises a course library without a subscription. iGolf describes phone-to-glasses data delivery. These are distinct implementation options.'),
('Eyewear and flag ranging  [6, 7]','US20150070649A1 describes glasses combining GPS and a laser rangefinder. US20160074724A1 describes thermal assistance in locating a flagstick and optical ranging. The proposed baseline avoids an onboard laser and uses a dated pin record.'),
('Wind, shot spread and club choice  [8, 9]','WO2025155466A1 describes club-specific dispersion patterns and their overlap with course features. US12528005B2 describes weather-based range prediction and club selection. The presence of these documents warrants a closer claim review.')]:sec(a,s)
band('QUESTION FOR A PROTOTYPE','Can a device withhold an unreliable pin label, substitute a clearly named green reference and interrupt an unfinished message before a swing? Compare that sequence with tap-to-hear and unconditional automatic speech at the same targets.')
sec('Limits of this review','This targeted English-language review covers selected public product pages and patent documents. Vendor claims have not been independently tested. The review does not establish a first disclosure, legal status, claim scope or freedom to operate. A complete search would include patent families, other languages and earlier non-patent literature.')

start(4,'2.2    RELATED WORK    /    SHOT TRACKING AND RECOVERY','What would this change?','The closest examples already combine several functions. The proposed distinction is how the glasses handle incomplete information between shots.')
for a,b in [
('Carryzone  [23]','The app describes carry ranges, tracer videos and walking guidance to a landing zone. Here, retain the original estimate and replace the walking cue with a local search area when position error becomes comparable to the remaining walk.'),
('AMA Caddy Pro and a HUD disclosure  [25, 26]','A seller advertises an in-lens trace starting at impact. An earlier patent publication describes an enhanced ball trajectory on eyewear. Here, start recording at impact, delay display until the swing clears and switch to a video inset if the overlay cannot be aligned.'),
('CaddieVision and ForeAI  [27, 28]','CaddieVision lists Lost Ball mode as a future feature. ForeAI describes camera detection with possible false positives. Here, a visible candidate remains separate from a player-confirmed ball. Only the latter can close a stroke record.')]:sec(a,b)
band('A TESTABLE DIFFERENCE','Compare a conventional tracer plus a map with the same sensors and an integrated shot record. Measure phone checks, wrong-ball confirmations, time to locate the ball and errors in the next distance. Report missing shots. No superiority or exclusive combination has been established.')

sec('Experimental evidence  [30, 31]','Wang et al. studied high-speed stereo tracking indoors. A moving frame outdoors changes both the lighting and the camera pose. Naruo et al. measured aerodynamic forces on a spinning golf ball and compared calculated and observed flight. These studies motivate separate tests of launch sensing and flight prediction. Neither establishes recovery accuracy for the proposed glasses.')
start(5,'3    METHODS    /    ONE SHOT RECORD','From the tee to the next shot','A worked example on a straight hole. Distances are horizontal and illustrative. The pin stays fixed throughout this example.')
for i,(a,b,d) in enumerate([
('At the tee','“Pin, 320 metres.”','Save the ball position as the origin. Check the active hole and the date of the pin record.'),
('At impact','No interruption','Time-stamp the shot and buffer observations. Keep speech and graphics off through the swing.'),
('Looking up','“Estimated carry, 168 metres.”','Draw the tracked segment. A monitor supplies the carry estimate. The first bounce is still unconfirmed.'),
('Walking','“Right rough, 25 metres to search area.”','Use the current walking position for navigation only. Do not count the route walked as shot distance.'),
('Ball identified','“Total, about 181 metres.”','Confirm the original ball at rest. Save this fix separately from the prediction. Retain both for evaluation.'),
('Next stroke','“Pin, about 140 metres.”','Calculate again from the new ball location. The endpoint becomes the next origin only if the ball is played there.')]):
 box(43,y,509,67, pale if i in (0,5) else '#F1F5F7');t(55,y+23,a,10,'b',green);t(173,y+19,b,10,'b');wrap(173,y+36,366,d,9.4,12.6);y+=71
y+=22
sec('Why a new measurement matters','Let the start be (0, 0), the pin (320, 0) and the ball (180, 20), in metres. The shot covers 181.1 m and the next distance is 141.4 m, rounded to 140 m for speech. Subtracting the shot distance from 320 m gives 138.9 m and ignores the lateral miss.')
sec('Which information survives a correction?','Store player, hole, stroke ID, time, source, coordinates and uncertainty for each observation. Keep the predicted search map unchanged. If the player corrects an endpoint, recompute total and remaining distance. A provisional ball starts its own record.')
start(6,'4.1    REMAINING DISTANCE','How far is left?','Use orientation to infer a request. Use an independent position or range source to decide which distance can be spoken.')
sec('A1    Select the hole and the target','Match the active hole to the course map. Require a stationary player near the ball and a stable head direction towards one green for a trial dwell of 0.8 seconds. A head sensor measures orientation. Eye tracking, if fitted and calibrated, can narrow the target. If two greens fit, request manual selection before speaking.')
sec('A2    Validate the distance source','Accept a course-supplied pin coordinate only if its hole ID, current placement date, map version and position inside the green agree. Use a common local east–north frame. Compute horizontal distance as the length of the vector from the player to the pin. A flag image alone supplies a bearing with no reliable depth.')
sec('A3    Bound uncertainty before rounding','Add conservative horizontal bounds for player position, pin position and ball-to-wearer offset. For example, 2 + 1 + 1 = 4 m. If the sum exceeds a trial 5 m limit or an input bound is unknown, reject the pin label. Apply a separate quality check to the green centre. Statistical accuracy radii must first be calibrated to a common coverage target.')
band('OPTIONAL CROSS-CHECK   /   PRACTICE','A paired rangefinder can supply a second reading. Compare only fresh readings to the same target in the same distance convention. If the uncertainty intervals do not overlap, suppress the pin call. Never average a suspect tree return with a mapped flag. Log the reason locally.')
sec('A4    Cancel stale messages','Give every candidate a key containing hole, target, map revision and stop number. Recheck the key and posture immediately before playback. On head-down, cancel queued and active audio, blank the overlay and discard only the cue key. Target a blackout within 0.5 s. Do not resume a partial message when the golfer looks up.')
sec('A5    Prevent repeats','Latch the last spoken target for that stop. A return glance alone cannot trigger another call. Re-arm after a confirmed new stop following movement, a hole change or an explicit tap. A corrected pin record invalidates the old cue and requires a fresh request. Keep raw distances separate from suggested landing points.')
start(7,'4.2    SHOT DISTANCE','How far did I hit it?','Carry ends at the first ground contact. Total distance ends at the resting ball. Use horizontal distances from the same start for both.')
box(43,184,509,161,ink)
t(59,206,'FIGURE 2    /    PRACTICE REPLAY    /    ILLUSTRATION ONLY',9,'b',white)
c.setStrokeColor(HexColor('#7996A0'));c.setLineWidth(1);c.line(64,842-301,527,842-301)
c.setLineWidth(3);c.setStrokeColor(HexColor('#83EBC2'));c.bezier(71,541,126,600,182,618,232,615)
c.setDash(5,4);c.setStrokeColor(HexColor('#FFCC76'));c.bezier(232,615,302,611,357,576,391,541);c.setDash()
for x,col in [(71,white),(391,'#FFCC76'),(493,white)]:
 c.setFillColor(HexColor(col));c.circle(x,541,4,fill=1,stroke=0)
t(76,271,'Tracked image',9,'b','#83EBC2');t(338,242,'Modelled segment',9,'b','#FFCC76')
t(60,322,'Start',9,'b',white);t(326,322,'First landing?',9,'b',white);t(456,322,'Ball found',9,'b',white)
y=371
sec('1    Record the start without disturbing the swing','With the ball still in place, mark the start by tap. An optional motion or impact detector can propose a shot for confirmation. Match by time and player. Reject practice swings, nearby impacts and duplicate triggers. Keep the display quiet until the player is upright and stable.')
sec('2    Report carry only with evidence','Use a verified landing fix or a labelled monitor estimate. If neither exists, leave carry blank. Use solid lines for tracked image points and dashed lines for a model estimate. A projected track is not a measured 3D flight. On ambiguous ball identity, show “Track lost” and retain the start mark. Never present the last visible point as the landing site.')
sec('3    Confirm the distance at the ball','Stand beside the original ball at rest and tap again. Calculate horizontal displacement between the two GPS fixes, including the effect of roll. Reject a drop, a provisional ball or a cart position as an endpoint. If location quality is poor, request a new fix or leave the distance unknown.')
band('EXAMPLE    /    TWO DIFFERENT MOMENTS','After the swing, a paired monitor might report “Estimated carry, 168 metres.” At the ball, GPS might report “Total, about 181 metres.” Without a landing estimate, announce only the total. Do not use the difference as a precise roll measurement or train the carry profile with total distance.')

start(8,'4.3    LIVE FLIGHT AND REPLAY','Where did it fly?','Start capturing at impact. Show the trace when the player looks up after the swing. If the ball is still airborne, extend the line as new observations arrive.')
box(43,185,509,148,ink)
t(57,205,'FIGURE 3    /    ILLUSTRATIVE VIEW    /    BALL STILL IN FLIGHT',9,'b',white)
c.setStrokeColor(HexColor('#8CE4C3'));c.setLineWidth(3);c.bezier(71,559,145,621,246,624,315,602)
c.setStrokeColor(HexColor('#FFD17D'));c.setDash(6,4);c.bezier(315,602,379,583,418,554,440,550);c.setDash()
c.ellipse(407,544,473,556,stroke=1,fill=0);c.setFillColor(white);c.circle(315,602,4,fill=1,stroke=0)
t(83,315,'Solid   /   observed',9,'b','#8CE4C3');t(317,315,'Dashed   /   predicted',9,'b','#FFD17D')
t(334,234,'Last observation',9,'r',white)
y=364
sec('Live mode    /    “Show flight”','Match time-stamped ball observations to the stroke. With calibrated 3D positions, transform the path into the current headset view on each update. Suppress the overlay if head tracking drifts. With a single uncalibrated camera, show the trail in a video inset only. Never pin that trail to real terrain.')
sec('When tracking stops','End the solid trace at the last reliable sample. Show a dashed extension only with a supported flight estimate. Update the predicted landing patch as data arrive. If the player looks up late, offer a labelled replay. Do not show an old recording as live flight.')
sec('Replay mode    /    “Show my last shot”','A tap or optional voice command plays the clip at normal, half or quarter speed. Offer alternative viewpoints only for a labelled 3D reconstruction. Compare shots from a common origin and scale. Save a favourite clip locally by request and ask before sharing.')
band('HANDOFF TO BALL SEARCH','Pass the final observed segment, any supported first-landing estimate and their uncertainty to the search model under the same stroke ID. If depth is unknown, transfer a bearing sector only when direction is calibrated. Otherwise keep the replay and omit navigation.')
start(9,'4.4    BALL LOCATION','Where should I look first?','Use the shot record to guide the golfer to a likely resting area. Confirm the ball on the ground before saving a final position.')
box(43,181,509,123,ink)
t(58,202,'FIGURE 4    /    OVERHEAD VIEW    /    PRACTICE EXAMPLE    •    NOT TO SCALE',8,'b',white)
for x,w,h,col in [(391,101,37,'#426670'),(393,48,23,green)]:
 c.setFillColor(HexColor(col));c.ellipse(x-w,842-247-h,x+w,842-247+h,stroke=0,fill=1)
c.setLineWidth(2);c.setStrokeColor(HexColor('#83EBC2'));c.line(70,592,174,592);c.setDash(4,4);c.setStrokeColor(HexColor('#FFCC76'));c.line(174,592,287,592);c.setDash()
for x in [70,174,287]:
 c.setFillColor(white);c.circle(x,592,3,fill=1,stroke=0)
t(59,273,'Tee',9,'b',white);t(119,230,'Last tracked point',9,'r',white);t(235,274,'Likely bounce',9,'r',white);t(360,250,'Search first',9,'b',white);t(369,296,'Wider search area',8,'r',white)
y=331
sec('1    Predict where the ball stopped','Anchor the shot at its GPS start and match its time to the selected player. Combine the last reliable bearing with a supported carry range from a paired monitor or calibrated tracking. For each plausible landing point, simulate short and long bounces and rolls using local slope, surface and moisture where known. Retain separate outcomes if a tree could deflect the ball.')
sec('2    Guide the walk, then stop pointing','Rank map cells by the share of simulated endpoints. Include GPS and heading uncertainty. For a stable heading, say “Right rough, 25 metres to the search area.” Update as the golfer walks. Inside the position uncertainty, switch to landmarks and a shaded patch. If only direction is known, show a sector without a distance. Never route through a hazard.')
sec('3    Search nearby and confirm','On request, scan visible grass with a phone or downward camera. Highlight possible balls and offer a magnified view of a personal marking. Hidden balls may be missed. Require the golfer to identify the ball. A tap saves its GPS fix with uncertainty. Mark searched strips for later review without ruling them out. Keep unconfirmed locations out of club statistics.')
band('VALIDATION    /    BEFORE ANY ACCURACY CLAIM','Freeze the predicted area before recovery. Compare against independently surveyed ball positions. Report area size alongside coverage, median and 90th-percentile error, time to find, false matches and unresolved attempts. Compare with a bearing-only search on fairway, rough and tree-lined shots.')
y=wrap(43,y,505,'Related work [23] already describes landing-zone guidance. Multi-view tracking requires time alignment [24]. This practice design has no verified metre-level accuracy.',9.4,13)+4
start(10,'5.1    IMPLEMENTATION    /    CAMERA OPTIONS','How many cameras are needed?','The lenses a player looks through and the cameras that observe the ball have separate jobs. Test the simplest configuration first.')
sec('Stage 1    No camera on the frame','Use two GPS marks for total distance [20]. Connect them on the course map with a straight line labelled “Endpoint distance”. Never invent a flight arc from two locations. Check short shots against the combined uncertainty of both fixes before displaying a number.')
sec('Stage 2    One stable camera','Place a phone behind the player, outside the swing area and aligned with the target. Record a short practice clip and follow the ball in image coordinates [21]. A moving eyewear camera can miss launch while the golfer looks down. Test it against the fixed phone with the same shots.')
sec('Stage 3    Two complementary views','Test a wide, downward-facing camera for launch and a narrower forward camera for flight. Use a shared clock, calibrated camera poses and head-motion compensation. Transfer a track only when timing, position and direction agree. If views do not overlap, show the gap. Two different viewing directions alone do not yield stereo depth.')
sec('Stage 4    Independent distance reference','Pair a compatible radar or optical launch monitor [22]. Record the device ID, shot time, measured or estimated status and units. Reject uncertain matches on crowded ranges. Assess 3D accuracy only where independent reference data exist. Compare carry with first impact and total with the surveyed resting point.')
band('FIELD TRIAL    /    RELEASE CRITERIA TO DEFINE BEFORE TESTING','Count all attempts, including missed launches and wrong balls. Report visible flight fraction, false associations, distance error, battery use, heat and frame weight. Test against sun, sky and trees. Require opt-in capture, a recording indicator and local deletion. Disable replay and coaching during rules-restricted play [10].')
start(11,'5.2    INTERCHANGEABLE OPTICS','One frame, two lens choices','A golfer can change the sun shield without disturbing vision correction. A new prescription need only change the inner insert, within the supported fit range.')
box(43,183,509,183,pale)
t(58,205,'FIGURE 5    /    TOP VIEW OF ONE EYE    •    SCHEMATIC',8,'b',green)
for x,h,a,b in [(151,38,'Outer shield','User changeable'),(278,34,'Display guide','Fixed to frame'),(410,30,'Rx insert','Optician fitted')]:
 c.setStrokeColor(HexColor(ink if x==278 else green));c.setLineWidth(8 if x==278 else 5)
 c.bezier(x,842-263+h,x-13,842-263+h/2,x-13,842-263-h/2,x,842-263-h)
 t(x-39,326,a,10,'b');t(x-39,342,b,8.6,'r',mut)
t(57,267,'Course',9,'b');t(499,267,'Eye',9,'b')
c.setStrokeColor(HexColor('#B47424'));c.setLineWidth(1.6)
c.line(98,579,490,579)
for d in [-5,5]:c.line(490,579,480,579+d)
c.setStrokeColor(HexColor(ink));c.line(271,607,271,620);box(260,215,23,9,ink);t(291,223,'Projector',8,'b')
y=396
sec('D1    Keep the electronics in the frame','Mount the GPS receiver, battery, motion sensor, controls and speakers in the frame. Give any camera its own unobstructed window. A passive shield has no electrical contacts. Releasing it must not reset the GPS fix, club profile or audio link. An audio-only model can omit the guide and projector and use a compatible single pair of prescription sun lenses.')
sec('D2    Change the shield at the course','Use keyed tabs at the bridge and a release latch at the temple. Engage the bridge first, then press the outer edge until it clicks. A mechanical stop keeps the shield off the display guide. Swap while stationary. Check both retention points and confirm an unobstructed view before moving. Keep a clear, UV-protective shield in the case for overcast play.')
sec('D3    Replace only the prescription insert','An optician fits a detachable inner carrier using the prescription for each eye, monocular pupil distances, fitting heights, wrap angle and lens-to-eye distance. Offer single-vision correction for distance, including astigmatism where supported. Evaluate progressives individually at ball and flag distances. A wearer without correction can omit the insert.')
band('DESIGN LIMIT','The display image travels through the inner correction. A new prescription may shift the visible image or reduce the usable viewing area. Recheck fit and display alignment. A conventional lens cannot replace a waveguide that carries the image.')
start(12,'5.3    SUNLIGHT AND VALIDATION','Changing light on the course','Preserve UV protection independently of visible tint and battery charge. Verify the assembled eyewear in each supported configuration.')
sec('D4    Passive or powered tint  [14–17]','Offer clear UV-filtering, fixed-tint and photochromic outer shields. For a UV-activated shield, place the responsive layer where it receives the activating light. Test across temperatures and record both darkening and clearing times. A polarised option can reduce glare. Check image brightness at different head angles. Polarisation alone does not establish UV protection.')
sec('D5    Optional electronic dimming','For manual or ambient-light control, put the powered tint layer in a separate outer module. A dedicated power branch isolates it from navigation and audio. Use a passive UV filter in every state. Specify a light-transmitting power-loss state, and verify it before use. Hold commanded tint steady during address and swing. Passive photochromic lenses cannot be frozen this way.')
sec('D6    After a swap','A latch switch pauses automatic calls and clears any pending pin message. Recheck seating, peripheral vision, sensor clearance and the visibility of a test symbol. If only the display check fails, retain tap-to-hear GPS distances. If a camera is obstructed, disable camera-dependent pin calls. If fit or ordinary vision is impaired, stop play and refit the eyewear.')
sec('D7    Prototype acceptance tests','Measure UV transmission, visible transmission and optical distortion for each stack. Test side coverage, sweat, fogging, latch wear, added weight and clearance for eyelashes. Compare target visibility, ball reading and display errors in sun and shade. Record GPS resets, lost audio and stale calls over repeated swaps. Report failures by shield and prescription type.')
t(43,y,'Related designs and guidance',13,'b',green)
y=wrap(43,y+20,507,'Clip-on sun filters, prescription inserts, adjustable dimming and modular displays have precedents. The proposed golf workflow remains untested. Product examples do not certify the compatibility of this assembly. See [18, 19].',10.1,14)+7
start(13,'5.4    SYSTEM CONFIGURATIONS','Modular hardware options','The full four-function design needs a tracking source. Add an in-lens display for live overlays. The entry model provides the two distance functions with GPS only.')
band('BASE FRAME    /    AUDIO FIRST','Include a passive UV-protective shield, battery, open-ear audio, a temple button and a Bluetooth link. A paired phone holds the map and provides GPS. Tap for a named green distance. Add two-point shot distance in software. This entry model requires a phone.')
t(43,y,'Selectable equipment',13,'b',green);y+=12
for i,(a,b,d) in enumerate([
('Optics','Select at fitting','Prescription insert, tint or photochromic shield. Powered dimming requires a compatible frame.'),
('Standalone GPS','Frame option','Add satellite receiver, local maps and storage. Retain audio if the phone disconnects.'),
('Look and listen','Sensor option','Add motion and heading sensors for the dwell trigger. Require a valid pin source as on page 6.'),
('Visual display','Frame option','Specify the projector and fixed guide at purchase. Keep the replaceable lenses separate.'),
('Practice caddie','Software option','Use personal carry, wind and dispersion. Run on a paired phone or compatible onboard processor.'),
('Flight and search','Tracking option','Start with a phone on a stand. Offer a paired monitor or camera-equipped frame separately.')]):
 box(43,y,509,43,pale if i%2==0 else '#F1F5F7');t(54,y+19,a,10,'b',green);t(54,y+35,b,8.6,'r',mut);wrap(199,y+18,341,d,9.35,13);y+=45
y+=18
sec('Profile setup for the first round','Let a player enter a handicap and optionally select a reference group (women, men or unspecified). Ask for the clubs actually carried and a measured 7-iron carry. Offer group estimates only if a relevant dataset has been validated. Skipping the question must preserve all measured-data features. Never infer a club from gender or handicap alone.')
sec('A practical upgrade path','A golfer can start with voice and a phone, then add a sun shield or enable shot history. A display or powered lens may require a different frame. Test component cost, weight, battery life and fitting time for each configuration before quoting savings.')
start(14,'5.5    OPTIONAL COACHING    /    PRACTICE ONLY','Wind and personal club choice','A handicap can guide the first conversation. Carry distance and shot spread determine whether a club is a plausible choice.')
sec('B1    Build the player profile','Ask for preferred units, a normal 7-iron carry and typical misses. Use an optional handicap band to suggest a starting level of detail, with a manual override. Never convert a handicap directly to metres. Record carry to first landing separately from total distance, including roll.')
sec('B2    Compare clubs against a landing area','For each club, store forward carry and lateral miss for comparable full shots, including mishits. Below a trial minimum of 10 shots per club, show the entered carry and withhold automatic rankings. With enough observations, place each shot on the practice map relative to the intended line. Count landings in the target and in mapped hazards separately. Among clubs within the selected hazard limit, rank by target hits as a fraction of attempts. If none qualifies, offer a shorter target for review.')
band('WORKED EXAMPLE   /   STILL AIR   /   INVENTED DATA','Target depth 135–150 m, width 24 m. Of 20 shots per club, the 7-iron lands 13 inside and 3 in water. The 6-iron lands 15 inside and 1 in water. For a practice limit of at most 2 water hits in 20, only the 6-iron qualifies. Say “Try six-iron.” These sample counts cannot guarantee safe clearance.')
sec('B3    Explain the wind source','Label the forecast with location and time. For wind speed v, true wind-from bearing w and true target bearing b, headwind = v cos(w − b) and wind from the right = v sin(w − b). Convert degrees to radians for software. A 4 m/s wind from 60° right of the target gives 2.0 m/s against and about 3.5 m/s from the right.')
sec('B4    Withhold fragile recommendations','Forecasts may miss gusts and shelter. An optional stationary practice sensor samples only its own site. Suppress stale wind data. Use matched club histories for similar wind conditions. If plausible wind scenarios change the winning club or evidence is sparse, give the raw distance only. A flag image alone should never produce a numerical wind speed.')
sec('B5    Treat fatigue as a question','Slow play may reflect a queue. After hole 12, offer a check only if several comparable carries have shortened. Ask the golfer to confirm before applying a temporary profile. Reset it after the round. Never add a club automatically from elapsed time alone.')

start(15,'6    RESULTS    /    SYNTHETIC DATA','What the software verifies','The reference script uses a local horizontal plane. All coordinates and distances below are in metres. The example contains no measured golf shots.')
sec('6.1    Definitions','Let S be the start, P the pin, B the confirmed resting ball, W the walker and C the centre of a circular search area of radius r. For points U and V, d(U,V) = √((Uₓ − Vₓ)² + (Uᵧ − Vᵧ)²). Total displacement is d(S,B). The next distance is d(B,P). Straight-line distance to the area is max(0, d(W,C) − r).')
t(43,y,'Table 1. One shot, before and after confirmation',12,'b',green)
y+=13
from shot_demo import example
ex=example()
d=ex['identified']
for i,(k,m,v) in enumerate([
('Initial distance','S = (0, 0), P = (320, 0)',d['initial_m']),
('Estimated carry','Supplied to the example',ex['input_carry_estimate_m']),
('Walk to area','W = (148, 20), C = (178, 20), r = 5',ex['searching']['walk_to_area_m']),
('Total displacement','B = (180, 20)',d['total_m']),
('Remaining distance','Distance from B to P',d['remaining_m']),
('Spoken distance','Round to the nearest 5 m',d['spoken_remaining_m'])]):
 box(43,y,509,32,pale if i%2==0 else '#F1F5F7')
 t(55,y+20,k,9.7,'b');t(206,y+20,m,9.4);t(483,y+20,str(v)+' m',10,'b',green);y+=34
y+=25
sec('6.2    Consequence of a lateral miss','Subtracting two rounded lengths gives 138.9 m. The coordinate-based result exceeds this shortcut by about 2.5 m. Even a perfect total distance cannot locate the ball without a direction. The example assumes the pin stays fixed and the golfer plays from B.')
sec('6.3    Verification and limits','Six tests cover the search state, an off-line shot, retention of the prediction, a walker inside the area, a ball past the pin and invalid radii. All six passed in Python 3.12.16. The code supplies a rounded value for speech. Audio, camera tracking, terrain, ball identification and position sensor errors remain outside the example.')
band('REPRODUCIBILITY','Run python shot_demo.py and compare its output with example.json. Run python -m unittest -v for the tests and python verify.py for the release checksums.')
start(16,'7    DISCUSSION    /    LIMITATIONS AND FIELD DESIGN','How to test the concept','The proposed interface could save attention, but missing or misleading cues may offset that benefit. The evaluation must include failed attempts.')
sec('7.1    Rules of Golf  [10, 29]','Rule 4.3a generally permits distance information and weather forecasts. It restricts measuring elevation changes, measuring wind speed on the course, using artificial objects to assess wind and recommending clubs or lines from ball location. For a conservative distance-only mode, disable all advice, wind, aiming graphics and adjustments, including on paired devices. If Model Local Rule G-5 applies, disable distance measurement too. Check local conditions with the Committee. No compliance certification is implied.')
sec('7.2    Field protocol','Counterbalance three interfaces across players and holes. Use tap-to-hear, automatic speech without the validation gate and the proposed design in supervised practice. Test stale pin records, adjacent greens, obscured flags, poor location fixes and interrupted speech. Compare with surveyed horizontal distances. Record false pin calls per attempt, valid pin coverage, absolute error, cue latency, speech at address and a short workload rating. Report by handicap band and retain failures and silent trials.')
sec('7.3    Publication status  [11–13]','A public technical disclosure may become prior art to the extent it teaches an implementation. A DOI identifies the record. It grants no patent rights or filing priority. Public release may prejudice later applications. The author intends this paper as a defensive publication.')

sec('7.4    Bias and failure modes','A search study restricted to recovered balls would omit the hardest shots. Fix a search time limit in advance and report unresolved attempts. Use independent observers to identify resting positions where possible. Retain cases without a reference fix in the missing-data count. A wide search region can inflate coverage, so report its area as well.')
band('INTERPRETATION','The numerical example describes one synthetic shot. Six passing code tests do not estimate a success rate for golfers. No participant data were collected.')
start(17,'8    FUTURE DIRECTIONS AND CONCLUSION','Recommended research priorities','These proposed versions describe dependencies and tests. No dates, performance targets or product availability are implied.')
sec('Priority 1    /    v1.1–v1.2    Flight and weather','Start with measured launch speed, angle and spin. Integrate gravity, drag and lift using velocity relative to the air [31]. Check zero-drag trajectories against the analytic solution and halve the integration step to test numerical convergence. Compare still-air and wind-aware models on held-out shots. Report carry error and cross-track error separately.')
sec('Priority 2    /    v1.3    Trace and replay','Begin with a fixed phone, then test head-mounted video on the same launches [30]. Compare traces against synchronised reference views. Record missed launches, track gaps, wrong-ball associations and delay to first display. Enable 3D replay only after checking depth against independent measurements.')
sec('Priority 3    /    v1.4    Recovery and handover','Compare a bearing alone, a map plus tracer and a shared record on matched practice holes. Freeze predictions before the search. Measure phone checks per stroke, time to find, area coverage, false confirmations and the error in the next distance. Set acceptable error margins and sample size after a separate feasibility pilot.')
sec('Priority 4    /    v1.5    Individual club choice','Compare a personal median-carry baseline with a dispersion-aware ranking on later rounds. Keep test rounds separate from training. Score target hits, hazard entries and withheld suggestions. Include players with sparse histories and report performance by experience level.')
sec('Priority 5    /    v2.0–v3.0    Phone and eyewear trials','Test the phone workflow first. Then compare voice alone with a display on the same frame. Measure workload, power draw and outdoor readability. Require optical checks after each lens swap. Suspend the trial if the display distracts a player through impact.')
band('CONCLUSION','A predicted area can guide a search. Only an identified endpoint should update the next shot. The geometry example implements this distinction. Whether it helps golfers is the central question for field testing.')
for j,(lo,hi,heading) in enumerate([(1,8,'Eyewear and shot planning'),(9,16,'Rules, publication and optics'),(17,24,'Optical systems and tracking'),(25,31,'Recovery and experimental studies')]):
 start(18+j,'REFERENCES    /    ANNOTATED SOURCES    %d OF 4'%(j+1),heading,'Reviewed 27 December 2026. Select any entry to open the source. Notes explain its relevance. Product descriptions and proposed features have not been independently tested.')
 for n in range(lo,hi+1):
  title,note,url=refs[n-1]
  top=y-12
  t(43,y,'[%d]'%n,10,'b',green)
  for l in simpleSplit(title,'b',9.6,466):
   t(80,y,l,9.6,'b',ink);y+=13
  y=wrap(80,y+1,465,note,9.45,12.7,mut)
  c.linkURL(url,(42,842-y,552,842-top),relative=0)
  box(43,y+2,508,0.8,pale);y+=18
print(21,y);assert y<805
c.save()
