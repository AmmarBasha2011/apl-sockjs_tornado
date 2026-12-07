"""مولّد تلقائياً — مكتبة sockjs_tornado لـ APL.

مكتبة sockjs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sockjs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOCKJS_TORNADO_FUNCS = {
    "سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور": "sockjs.tornado.stats.StatsCollector",
    "سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_باك_ريكف": "sockjs.tornado.stats.StatsCollector.on_pack_recv",
    "سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_باك_سينت": "sockjs.tornado.stats.StatsCollector.on_pack_sent",
    "سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_سيس_كلوسيد": "sockjs.tornado.stats.StatsCollector.on_sess_closed",
    "سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_سيس_وبينيد": "sockjs.tornado.stats.StatsCollector.on_sess_opened",
    "سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_كون_كلوسيد": "sockjs.tornado.stats.StatsCollector.on_conn_closed",
    "سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_كون_وبينيد": "sockjs.tornado.stats.StatsCollector.on_conn_opened",
    "سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_فرّغ": "sockjs.tornado.stats.StatsCollector.dump",
    "سوكجس_تورنادو_إحصاءات_موفينج_متوسط": "sockjs.tornado.stats.MovingAverage",
    "سوكجس_تورنادو_إحصاءات_موفينج_متوسط_أضف": "sockjs.tornado.stats.MovingAverage.add",
    "سوكجس_تورنادو_إحصاءات_موفينج_متوسط_فلوش": "sockjs.tornado.stats.MovingAverage.flush",
    "سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير": "sockjs.tornado.basehandler.BaseHandler",
    "سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_بريبار": "sockjs.tornado.basehandler.BaseHandler.prepare",
    "سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_ديسابل_ذاكرة_مؤقتة": "sockjs.tornado.basehandler.BaseHandler.disable_cache",
    "سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_ساف_فينيش": "sockjs.tornado.basehandler.BaseHandler.safe_finish",
    "سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_عند_كونيكتيون_أغلق": "sockjs.tornado.basehandler.BaseHandler.on_connection_close",
    "سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_فينيش": "sockjs.tornado.basehandler.BaseHandler.finish",
    "سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_هاندل_سيسيون_كوكي": "sockjs.tornado.basehandler.BaseHandler.handle_session_cookie",
    "سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_ينابل_ذاكرة_مؤقتة": "sockjs.tornado.basehandler.BaseHandler.enable_cache",
    "سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_ينيتياليز": "sockjs.tornado.basehandler.BaseHandler.initialize",
    "سوكجس_تورنادو_باسيهاندلير_بريفليغت_هاندلير": "sockjs.tornado.basehandler.PreflightHandler",
    "سوكجس_تورنادو_باسيهاندلير_بريفليغت_هاندلير_بريفليغت": "sockjs.tornado.basehandler.PreflightHandler.preflight",
    "سوكجس_تورنادو_باسيهاندلير_بريفليغت_هاندلير_خيارات": "sockjs.tornado.basehandler.PreflightHandler.options",
    "سوكجس_تورنادو_باسيهاندلير_بريفليغت_هاندلير_فيريفي_وريجين": "sockjs.tornado.basehandler.PreflightHandler.verify_origin",
    "سوكجس_تورنادو_بروتو_ديسكونيكت": "sockjs.tornado.proto.disconnect",
    "سوكجس_تورنادو_بيريوديك_رد_نداء": "sockjs.tornado.periodic.Callback",
    "سوكجس_تورنادو_بيريوديك_رد_نداء_إيقاف": "sockjs.tornado.periodic.Callback.stop",
    "سوكجس_تورنادو_بيريوديك_رد_نداء_بدء": "sockjs.tornado.periodic.Callback.start",
    "سوكجس_تورنادو_بيريوديك_رد_نداء_تأخير": "sockjs.tornado.periodic.Callback.delay",
    "سوكجس_تورنادو_بيريوديك_رد_نداء_كالكولات_التالي_شغّل": "sockjs.tornado.periodic.Callback.calculate_next_run",
    "سوكجس_تورنادو_ترانسبورتس_أساس_أساس_ترانسبورت_ميكسين": "sockjs.tornado.transports.base.BaseTransportMixin",
    "سوكجس_تورنادو_ترانسبورتس_أساس_أساس_ترانسبورت_ميكسين_جلب_كون_معلومات": "sockjs.tornado.transports.base.BaseTransportMixin.get_conn_info",
    "سوكجس_تورنادو_ترانسبورتس_أساس_أساس_ترانسبورت_ميكسين_سيسيون_كلوسيد": "sockjs.tornado.transports.base.BaseTransportMixin.session_closed",
    "سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس": "sockjs.tornado.transports.pollingbase.PollingTransportBase",
    "سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_تشيك_كسرف_كوكي": "sockjs.tornado.transports.pollingbase.PollingTransportBase.check_xsrf_cookie",
    "سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_سيسيون_كلوسيد": "sockjs.tornado.transports.pollingbase.PollingTransportBase.session_closed",
    "سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_سيند_كومبليت": "sockjs.tornado.transports.pollingbase.PollingTransportBase.send_complete",
    "سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_سيند_ميساج": "sockjs.tornado.transports.pollingbase.PollingTransportBase.send_message",
    "سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_عند_كونيكتيون_أغلق": "sockjs.tornado.transports.pollingbase.PollingTransportBase.on_connection_close",
    "سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_ينيتياليز": "sockjs.tornado.transports.pollingbase.PollingTransportBase.initialize",
    "سوكجس_تورنادو_ترانسبورتس_جسونب_JSONP_ترانسبورت": "sockjs.tornado.transports.jsonp.JSONPTransport",
    "سوكجس_تورنادو_ترانسبورتس_جسونب_JSONP_ترانسبورت_جلب": "sockjs.tornado.transports.jsonp.JSONPTransport.get",
    "سوكجس_تورنادو_ترانسبورتس_جسونب_JSONP_ترانسبورت_سيند_باك": "sockjs.tornado.transports.jsonp.JSONPTransport.send_pack",
    "سوكجس_تورنادو_ترانسبورتس_جسونب_JSONP_سيند_هاندلير": "sockjs.tornado.transports.jsonp.JSONPSendHandler",
    "سوكجس_تورنادو_ترانسبورتس_جسونب_JSONP_سيند_هاندلير_بوست": "sockjs.tornado.transports.jsonp.JSONPSendHandler.post",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_سيسيون": "sockjs.tornado.transports.rawwebsocket.RawSession",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_سيسيون_سيند_ميساج": "sockjs.tornado.transports.rawwebsocket.RawSession.send_message",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_سيسيون_عند_ميساج": "sockjs.tornado.transports.rawwebsocket.RawSession.on_message",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت": "sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_افتح": "sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.open",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_الو_درافت_76": "sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.allow_draft76",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_سيسيون_كلوسيد": "sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.session_closed",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_سيند_باك": "sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.send_pack",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_عند_أغلق": "sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.on_close",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_عند_ميساج": "sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.on_message",
    "سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_ينيتياليز": "sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.initialize",
    "سوكجس_تورنادو_ترانسبورتس_ستريمينجباس_ستريمينج_ترانسبورت_أساس": "sockjs.tornado.transports.streamingbase.StreamingTransportBase",
    "سوكجس_تورنادو_ترانسبورتس_ستريمينجباس_ستريمينج_ترانسبورت_أساس_سيند_كومبليت": "sockjs.tornado.transports.streamingbase.StreamingTransportBase.send_complete",
    "سوكجس_تورنادو_ترانسبورتس_ستريمينجباس_ستريمينج_ترانسبورت_أساس_شاولد_فينيش": "sockjs.tornado.transports.streamingbase.StreamingTransportBase.should_finish",
    "سوكجس_تورنادو_ترانسبورتس_ستريمينجباس_ستريمينج_ترانسبورت_أساس_نوتيفي_سينت": "sockjs.tornado.transports.streamingbase.StreamingTransportBase.notify_sent",
    "سوكجس_تورنادو_ترانسبورتس_ستريمينجباس_ستريمينج_ترانسبورت_أساس_ينيتياليز": "sockjs.tornado.transports.streamingbase.StreamingTransportBase.initialize",
    "سوكجس_تورنادو_ترانسبورتس_كسهر_كسهر_بولينج_ترانسبورت": "sockjs.tornado.transports.xhr.XhrPollingTransport",
    "سوكجس_تورنادو_ترانسبورتس_كسهر_كسهر_بولينج_ترانسبورت_بوست": "sockjs.tornado.transports.xhr.XhrPollingTransport.post",
    "سوكجس_تورنادو_ترانسبورتس_كسهر_كسهر_بولينج_ترانسبورت_سيند_باك": "sockjs.tornado.transports.xhr.XhrPollingTransport.send_pack",
    "سوكجس_تورنادو_ترانسبورتس_كسهر_كسهر_سيند_هاندلير": "sockjs.tornado.transports.xhr.XhrSendHandler",
    "سوكجس_تورنادو_ترانسبورتس_كسهر_كسهر_سيند_هاندلير_بوست": "sockjs.tornado.transports.xhr.XhrSendHandler.post",
    "سوكجس_تورنادو_ترانسبورتس_كسهرستريمينج_كسهر_ستريمينج_ترانسبورت": "sockjs.tornado.transports.xhrstreaming.XhrStreamingTransport",
    "سوكجس_تورنادو_ترانسبورتس_كسهرستريمينج_كسهر_ستريمينج_ترانسبورت_بوست": "sockjs.tornado.transports.xhrstreaming.XhrStreamingTransport.post",
    "سوكجس_تورنادو_ترانسبورتس_كسهرستريمينج_كسهر_ستريمينج_ترانسبورت_سيند_باك": "sockjs.tornado.transports.xhrstreaming.XhrStreamingTransport.send_pack",
    "سوكجس_تورنادو_ترانسبورتس_هتملفيل_هتمل_ملف_ترانسبورت": "sockjs.tornado.transports.htmlfile.HtmlFileTransport",
    "سوكجس_تورنادو_ترانسبورتس_هتملفيل_هتمل_ملف_ترانسبورت_جلب": "sockjs.tornado.transports.htmlfile.HtmlFileTransport.get",
    "سوكجس_تورنادو_ترانسبورتس_هتملفيل_هتمل_ملف_ترانسبورت_سيند_باك": "sockjs.tornado.transports.htmlfile.HtmlFileTransport.send_pack",
    "سوكجس_تورنادو_ترانسبورتس_هتملفيل_هتمل_ملف_ترانسبورت_ينيتياليز": "sockjs.tornado.transports.htmlfile.HtmlFileTransport.initialize",
    "سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت": "sockjs.tornado.transports.websocket.WebSocketTransport",
    "سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_افتح": "sockjs.tornado.transports.websocket.WebSocketTransport.open",
    "سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_الو_درافت_76": "sockjs.tornado.transports.websocket.WebSocketTransport.allow_draft76",
    "سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_اوتو_ديكود": "sockjs.tornado.transports.websocket.WebSocketTransport.auto_decode",
    "سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_سيسيون_كلوسيد": "sockjs.tornado.transports.websocket.WebSocketTransport.session_closed",
    "سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_سيند_باك": "sockjs.tornado.transports.websocket.WebSocketTransport.send_pack",
    "سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_عند_أغلق": "sockjs.tornado.transports.websocket.WebSocketTransport.on_close",
    "سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_عند_ميساج": "sockjs.tornado.transports.websocket.WebSocketTransport.on_message",
    "سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_ينيتياليز": "sockjs.tornado.transports.websocket.WebSocketTransport.initialize",
    "سوكجس_تورنادو_ترانسبورتس_يفينتساورك_يفينت_ساورك_ترانسبورت": "sockjs.tornado.transports.eventsource.EventSourceTransport",
    "سوكجس_تورنادو_ترانسبورتس_يفينتساورك_يفينت_ساورك_ترانسبورت_جلب": "sockjs.tornado.transports.eventsource.EventSourceTransport.get",
    "سوكجس_تورنادو_ترانسبورتس_يفينتساورك_يفينت_ساورك_ترانسبورت_سيند_باك": "sockjs.tornado.transports.eventsource.EventSourceTransport.send_pack",
    "سوكجس_تورنادو_راوتير_سوك_JS_راوتير": "sockjs.tornado.router.SockJSRouter",
    "سوكجس_تورنادو_راوتير_سوك_JS_راوتير_إنشاء_سيسيون": "sockjs.tornado.router.SockJSRouter.create_session",
    "سوكجس_تورنادو_راوتير_سوك_JS_راوتير_ابلي_راوتيس": "sockjs.tornado.router.SockJSRouter.apply_routes",
    "سوكجس_تورنادو_راوتير_سوك_JS_راوتير_برودكاست": "sockjs.tornado.router.SockJSRouter.broadcast",
    "سوكجس_تورنادو_راوتير_سوك_JS_راوتير_جلب_سيسيون": "sockjs.tornado.router.SockJSRouter.get_session",
    "سوكجس_تورنادو_راوتير_سوك_JS_راوتير_جلب_كونيكتيون_كلاس": "sockjs.tornado.router.SockJSRouter.get_connection_class",
    "سوكجس_تورنادو_ستاتيك_I_فرام_هاندلير": "sockjs.tornado.static.IFrameHandler",
    "سوكجس_تورنادو_ستاتيك_I_فرام_هاندلير_جلب": "sockjs.tornado.static.IFrameHandler.get",
    "سوكجس_تورنادو_ستاتيك_تشونكينج_تيست_هاندلير": "sockjs.tornado.static.ChunkingTestHandler",
    "سوكجس_تورنادو_ستاتيك_تشونكينج_تيست_هاندلير_بوست": "sockjs.tornado.static.ChunkingTestHandler.post",
    "سوكجس_تورنادو_ستاتيك_تشونكينج_تيست_هاندلير_ينيتياليز": "sockjs.tornado.static.ChunkingTestHandler.initialize",
    "سوكجس_تورنادو_ستاتيك_جريتينجس_هاندلير": "sockjs.tornado.static.GreetingsHandler",
    "سوكجس_تورنادو_ستاتيك_جريتينجس_هاندلير_جلب": "sockjs.tornado.static.GreetingsHandler.get",
    "سوكجس_تورنادو_ستاتيك_جريتينجس_هاندلير_ينيتياليز": "sockjs.tornado.static.GreetingsHandler.initialize",
    "سوكجس_تورنادو_ستاتيك_معلومات_هاندلير": "sockjs.tornado.static.InfoHandler",
    "سوكجس_تورنادو_ستاتيك_معلومات_هاندلير_جلب": "sockjs.tornado.static.InfoHandler.get",
    "سوكجس_تورنادو_ستاتيك_معلومات_هاندلير_ينيتياليز": "sockjs.tornado.static.InfoHandler.initialize",
    "سوكجس_تورنادو_سيسيون_أساس_سيسيون": "sockjs.tornado.session.BaseSession",
    "سوكجس_تورنادو_سيسيون_أساس_سيسيون_أغلق": "sockjs.tornado.session.BaseSession.close",
    "سوكجس_تورنادو_سيسيون_أساس_سيسيون_احذف_هاندلير": "sockjs.tornado.session.BaseSession.remove_handler",
    "سوكجس_تورنادو_سيسيون_أساس_سيسيون_برودكاست": "sockjs.tornado.session.BaseSession.broadcast",
    "سوكجس_تورنادو_سيسيون_أساس_سيسيون_جلب_أغلق_ريسون": "sockjs.tornado.session.BaseSession.get_close_reason",
    "سوكجس_تورنادو_سيسيون_أساس_سيسيون_ديليد_أغلق": "sockjs.tornado.session.BaseSession.delayed_close",
    "سوكجس_تورنادو_سيسيون_أساس_سيسيون_سيند_جسونيفيد": "sockjs.tornado.session.BaseSession.send_jsonified",
    "سوكجس_تورنادو_سيسيون_أساس_سيسيون_سيند_ميساج": "sockjs.tornado.session.BaseSession.send_message",
    "سوكجس_تورنادو_سيسيون_أساس_سيسيون_ضبط_هاندلير": "sockjs.tornado.session.BaseSession.set_handler",
    "سوكجس_تورنادو_سيسيون_أساس_سيسيون_فيريفي_حالة": "sockjs.tornado.session.BaseSession.verify_state",
    "سوكجس_تورنادو_سيسيون_سيسيون": "sockjs.tornado.session.Session",
    "سوكجس_تورنادو_سيسيون_سيسيون_أغلق": "sockjs.tornado.session.Session.close",
    "سوكجس_تورنادو_سيسيون_سيسيون_إيقاف_هيرتبيت": "sockjs.tornado.session.Session.stop_heartbeat",
    "سوكجس_تورنادو_سيسيون_سيسيون_احذف_هاندلير": "sockjs.tornado.session.Session.remove_handler",
    "سوكجس_تورنادو_سيسيون_سيسيون_بدء_هيرتبيت": "sockjs.tornado.session.Session.start_heartbeat",
    "سوكجس_تورنادو_سيسيون_سيسيون_تأخير_هيرتبيت": "sockjs.tornado.session.Session.delay_heartbeat",
    "سوكجس_تورنادو_سيسيون_سيسيون_سيند_جسونيفيد": "sockjs.tornado.session.Session.send_jsonified",
    "سوكجس_تورنادو_سيسيون_سيسيون_سيند_ميساج": "sockjs.tornado.session.Session.send_message",
    "سوكجس_تورنادو_سيسيون_سيسيون_ضبط_هاندلير": "sockjs.tornado.session.Session.set_handler",
    "سوكجس_تورنادو_سيسيون_سيسيون_عند_احذف": "sockjs.tornado.session.Session.on_delete",
    "سوكجس_تورنادو_سيسيون_سيسيون_عند_ميساجيس": "sockjs.tornado.session.Session.on_messages",
    "سوكجس_تورنادو_سيسيون_سيسيون_فلوش": "sockjs.tornado.session.Session.flush",
    "سوكجس_تورنادو_سيسيون_سيسيون_فيريفي_حالة": "sockjs.tornado.session.Session.verify_state",
    "سوكجس_تورنادو_سيسيون_كونيكتيون_معلومات": "sockjs.tornado.session.ConnectionInfo",
    "سوكجس_تورنادو_سيسيون_كونيكتيون_معلومات_جلب_ارجومينت": "sockjs.tornado.session.ConnectionInfo.get_argument",
    "سوكجس_تورنادو_سيسيون_كونيكتيون_معلومات_جلب_كوكي": "sockjs.tornado.session.ConnectionInfo.get_cookie",
    "سوكجس_تورنادو_سيسيون_كونيكتيون_معلومات_جلب_هيدير": "sockjs.tornado.session.ConnectionInfo.get_header",
    "سوكجس_تورنادو_سيسيونكونتينير_سيسيون_كونتينير": "sockjs.tornado.sessioncontainer.SessionContainer",
    "سوكجس_تورنادو_سيسيونكونتينير_سيسيون_كونتينير_أضف": "sockjs.tornado.sessioncontainer.SessionContainer.add",
    "سوكجس_تورنادو_سيسيونكونتينير_سيسيون_كونتينير_احذف": "sockjs.tornado.sessioncontainer.SessionContainer.remove",
    "سوكجس_تورنادو_سيسيونكونتينير_سيسيون_كونتينير_انتهاء": "sockjs.tornado.sessioncontainer.SessionContainer.expire",
    "سوكجس_تورنادو_سيسيونكونتينير_سيسيون_كونتينير_جلب": "sockjs.tornado.sessioncontainer.SessionContainer.get",
    "سوكجس_تورنادو_سيسيونكونتينير_سيسيون_ميكسين": "sockjs.tornado.sessioncontainer.SessionMixin",
    "سوكجس_تورنادو_سيسيونكونتينير_سيسيون_ميكسين_بروموت": "sockjs.tornado.sessioncontainer.SessionMixin.promote",
    "سوكجس_تورنادو_سيسيونكونتينير_سيسيون_ميكسين_عند_احذف": "sockjs.tornado.sessioncontainer.SessionMixin.on_delete",
    "سوكجس_تورنادو_سيسيونكونتينير_سيسيون_ميكسين_هل_اليف": "sockjs.tornado.sessioncontainer.SessionMixin.is_alive",
    "سوكجس_تورنادو_كون_سوك_JS_كونيكتيون": "sockjs.tornado.conn.SockJSConnection",
    "سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_أغلق": "sockjs.tornado.conn.SockJSConnection.close",
    "سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_برودكاست": "sockjs.tornado.conn.SockJSConnection.broadcast",
    "سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_سيند": "sockjs.tornado.conn.SockJSConnection.send",
    "سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_عند_أغلق": "sockjs.tornado.conn.SockJSConnection.on_close",
    "سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_عند_افتح": "sockjs.tornado.conn.SockJSConnection.on_open",
    "سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_عند_ميساج": "sockjs.tornado.conn.SockJSConnection.on_message",
    "سوكجس_تورنادو_ميجرات_ويبسوكيت_هاندلير": "sockjs.tornado.migrate.WebsocketHandler",
    "سوكجس_تورنادو_ميجرات_ويبسوكيت_هاندلير_افتح": "sockjs.tornado.migrate.WebsocketHandler.open",
    "سوكجس_تورنادو_ميجرات_ويبسوكيت_هاندلير_اكتب_ميساج": "sockjs.tornado.migrate.WebsocketHandler.write_message",
    "سوكجس_تورنادو_ميجرات_ويبسوكيت_هاندلير_عند_افتح": "sockjs.tornado.migrate.WebsocketHandler.on_open",
    "سوكجس_تورنادو_وتيل_اسينتشروناوس": "sockjs.tornado.util.asynchronous",
    "سوكجس_تورنادو_وتيل_بايتات_إلى_نص": "sockjs.tornado.util.bytes_to_str",
    "سوكجس_تورنادو_وتيل_نص_إلى_بايتات": "sockjs.tornado.util.str_to_bytes",
    "سوكجس_تورنادو_ويبسوكيت_سوك_JS_ويب_سوكيت_هاندلير": "sockjs.tornado.websocket.SockJSWebSocketHandler",
    "سوكجس_تورنادو_ويبسوكيت_سوك_JS_ويب_سوكيت_هاندلير_ابورت_كونيكتيون": "sockjs.tornado.websocket.SockJSWebSocketHandler.abort_connection",
    "سوكجس_تورنادو_ويبسوكيت_سوك_JS_ويب_سوكيت_هاندلير_تشيك_وريجين": "sockjs.tornado.websocket.SockJSWebSocketHandler.check_origin",
}

SOCKJS_TORNADO_CONSTS = {
    "سوكجس_تورنادو_باسيهاندلير_CACHE_TIME": "sockjs.tornado.basehandler.CACHE_TIME",
    "سوكجس_تورنادو_بروتو_ديسكونيكت_2": "sockjs.tornado.proto.DISCONNECT",
    "سوكجس_تورنادو_بروتو_كونيكت": "sockjs.tornado.proto.CONNECT",
    "سوكجس_تورنادو_بروتو_ميساج": "sockjs.tornado.proto.MESSAGE",
    "سوكجس_تورنادو_بروتو_هيرتبيت": "sockjs.tornado.proto.HEARTBEAT",
    "سوكجس_تورنادو_ترانسبورتس_هتملفيل_هتملفيل_HEAD": "sockjs.tornado.transports.htmlfile.HTMLFILE_HEAD",
    "سوكجس_تورنادو_ستاتيك_أقصى_حجم": "sockjs.tornado.static.MAXSIZE",
    "سوكجس_تورنادو_ستاتيك_يفرام_TEXT": "sockjs.tornado.static.IFRAME_TEXT",
    "سوكجس_تورنادو_سيسيون_OPEN": "sockjs.tornado.session.OPEN",
    "سوكجس_تورنادو_سيسيون_كلوسيد": "sockjs.tornado.session.CLOSED",
    "سوكجس_تورنادو_سيسيون_كلوسينج": "sockjs.tornado.session.CLOSING",
    "سوكجس_تورنادو_سيسيون_كونيكتينج": "sockjs.tornado.session.CONNECTING",
    "سوكجس_تورنادو_وتيل_PY3": "sockjs.tornado.util.PY3",
    "سوكجس_تورنادو_وتيل_أقصى_حجم": "sockjs.tornado.util.MAXSIZE",
}

IMPORT_MODULES = ['sockjs', 'sockjs.tornado.basehandler', 'sockjs.tornado.conn', 'sockjs.tornado.migrate', 'sockjs.tornado.periodic', 'sockjs.tornado.proto', 'sockjs.tornado.router', 'sockjs.tornado.session', 'sockjs.tornado.sessioncontainer', 'sockjs.tornado.static', 'sockjs.tornado.stats', 'sockjs.tornado.transports.base', 'sockjs.tornado.transports.eventsource', 'sockjs.tornado.transports.htmlfile', 'sockjs.tornado.transports.jsonp', 'sockjs.tornado.transports.pollingbase', 'sockjs.tornado.transports.rawwebsocket', 'sockjs.tornado.transports.streamingbase', 'sockjs.tornado.transports.websocket', 'sockjs.tornado.transports.xhr', 'sockjs.tornado.transports.xhrstreaming', 'sockjs.tornado.util', 'sockjs.tornado.websocket']
IMPORT_CHECK = r"(?<![\w.])(?:sockjs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOCKJS_TORNADO_HELP = [
    "# sockjs_tornado - مكتبة sockjs للغة APL",
]

_SOCKJS_TORNADO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sockjs_tornado_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOCKJS_TORNADO_CONSTS:
        return SOCKJS_TORNADO_CONSTS[word]
    if word in SOCKJS_TORNADO_FUNCS:
        return SOCKJS_TORNADO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOCKJS_TORNADO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOCKJS_TORNADO_TOKEN.sub(_sockjs_tornado_replace, text)
