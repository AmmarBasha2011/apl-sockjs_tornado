# مكتبة sockjs_tornado للغة APL

مكتبة sockjs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sockjs`.

## التثبيت

```
عمار مكتبة تحميل sockjs_tornado
```

أو من داخل مشروعك:

```apl
استورد sockjs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sockjs`، فلازم تكون متسطبة:

```
pip install sockjs-tornado
```

## الكلمات اللي بتضيفها

**169 عنصراً عربياً** (الدوال: 155، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور` | `sockjs.tornado.stats.StatsCollector` | دالة |
| `سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_باك_ريكف` | `sockjs.tornado.stats.StatsCollector.on_pack_recv` | دالة |
| `سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_باك_سينت` | `sockjs.tornado.stats.StatsCollector.on_pack_sent` | دالة |
| `سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_سيس_كلوسيد` | `sockjs.tornado.stats.StatsCollector.on_sess_closed` | دالة |
| `سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_سيس_وبينيد` | `sockjs.tornado.stats.StatsCollector.on_sess_opened` | دالة |
| `سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_كون_كلوسيد` | `sockjs.tornado.stats.StatsCollector.on_conn_closed` | دالة |
| `سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_عند_كون_وبينيد` | `sockjs.tornado.stats.StatsCollector.on_conn_opened` | دالة |
| `سوكجس_تورنادو_إحصاءات_إحصاءات_كوليكتور_فرّغ` | `sockjs.tornado.stats.StatsCollector.dump` | دالة |
| `سوكجس_تورنادو_إحصاءات_موفينج_متوسط` | `sockjs.tornado.stats.MovingAverage` | دالة |
| `سوكجس_تورنادو_إحصاءات_موفينج_متوسط_أضف` | `sockjs.tornado.stats.MovingAverage.add` | دالة |
| `سوكجس_تورنادو_إحصاءات_موفينج_متوسط_فلوش` | `sockjs.tornado.stats.MovingAverage.flush` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير` | `sockjs.tornado.basehandler.BaseHandler` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_بريبار` | `sockjs.tornado.basehandler.BaseHandler.prepare` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_ديسابل_ذاكرة_مؤقتة` | `sockjs.tornado.basehandler.BaseHandler.disable_cache` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_ساف_فينيش` | `sockjs.tornado.basehandler.BaseHandler.safe_finish` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_عند_كونيكتيون_أغلق` | `sockjs.tornado.basehandler.BaseHandler.on_connection_close` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_فينيش` | `sockjs.tornado.basehandler.BaseHandler.finish` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_هاندل_سيسيون_كوكي` | `sockjs.tornado.basehandler.BaseHandler.handle_session_cookie` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_ينابل_ذاكرة_مؤقتة` | `sockjs.tornado.basehandler.BaseHandler.enable_cache` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_أساس_هاندلير_ينيتياليز` | `sockjs.tornado.basehandler.BaseHandler.initialize` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_بريفليغت_هاندلير` | `sockjs.tornado.basehandler.PreflightHandler` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_بريفليغت_هاندلير_بريفليغت` | `sockjs.tornado.basehandler.PreflightHandler.preflight` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_بريفليغت_هاندلير_خيارات` | `sockjs.tornado.basehandler.PreflightHandler.options` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_بريفليغت_هاندلير_فيريفي_وريجين` | `sockjs.tornado.basehandler.PreflightHandler.verify_origin` | دالة |
| `سوكجس_تورنادو_بروتو_ديسكونيكت` | `sockjs.tornado.proto.disconnect` | دالة |
| `سوكجس_تورنادو_بيريوديك_رد_نداء` | `sockjs.tornado.periodic.Callback` | دالة |
| `سوكجس_تورنادو_بيريوديك_رد_نداء_إيقاف` | `sockjs.tornado.periodic.Callback.stop` | دالة |
| `سوكجس_تورنادو_بيريوديك_رد_نداء_بدء` | `sockjs.tornado.periodic.Callback.start` | دالة |
| `سوكجس_تورنادو_بيريوديك_رد_نداء_تأخير` | `sockjs.tornado.periodic.Callback.delay` | دالة |
| `سوكجس_تورنادو_بيريوديك_رد_نداء_كالكولات_التالي_شغّل` | `sockjs.tornado.periodic.Callback.calculate_next_run` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_أساس_أساس_ترانسبورت_ميكسين` | `sockjs.tornado.transports.base.BaseTransportMixin` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_أساس_أساس_ترانسبورت_ميكسين_جلب_كون_معلومات` | `sockjs.tornado.transports.base.BaseTransportMixin.get_conn_info` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_أساس_أساس_ترانسبورت_ميكسين_سيسيون_كلوسيد` | `sockjs.tornado.transports.base.BaseTransportMixin.session_closed` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس` | `sockjs.tornado.transports.pollingbase.PollingTransportBase` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_تشيك_كسرف_كوكي` | `sockjs.tornado.transports.pollingbase.PollingTransportBase.check_xsrf_cookie` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_سيسيون_كلوسيد` | `sockjs.tornado.transports.pollingbase.PollingTransportBase.session_closed` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_سيند_كومبليت` | `sockjs.tornado.transports.pollingbase.PollingTransportBase.send_complete` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_سيند_ميساج` | `sockjs.tornado.transports.pollingbase.PollingTransportBase.send_message` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_عند_كونيكتيون_أغلق` | `sockjs.tornado.transports.pollingbase.PollingTransportBase.on_connection_close` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_بولينجباس_بولينج_ترانسبورت_أساس_ينيتياليز` | `sockjs.tornado.transports.pollingbase.PollingTransportBase.initialize` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_جسونب_JSONP_ترانسبورت` | `sockjs.tornado.transports.jsonp.JSONPTransport` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_جسونب_JSONP_ترانسبورت_جلب` | `sockjs.tornado.transports.jsonp.JSONPTransport.get` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_جسونب_JSONP_ترانسبورت_سيند_باك` | `sockjs.tornado.transports.jsonp.JSONPTransport.send_pack` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_جسونب_JSONP_سيند_هاندلير` | `sockjs.tornado.transports.jsonp.JSONPSendHandler` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_جسونب_JSONP_سيند_هاندلير_بوست` | `sockjs.tornado.transports.jsonp.JSONPSendHandler.post` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_سيسيون` | `sockjs.tornado.transports.rawwebsocket.RawSession` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_سيسيون_سيند_ميساج` | `sockjs.tornado.transports.rawwebsocket.RawSession.send_message` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_سيسيون_عند_ميساج` | `sockjs.tornado.transports.rawwebsocket.RawSession.on_message` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت` | `sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_افتح` | `sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.open` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_الو_درافت_76` | `sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.allow_draft76` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_سيسيون_كلوسيد` | `sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.session_closed` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_سيند_باك` | `sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.send_pack` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_عند_أغلق` | `sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.on_close` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_عند_ميساج` | `sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.on_message` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_راويبسوكيت_راو_ويب_سوكيت_ترانسبورت_ينيتياليز` | `sockjs.tornado.transports.rawwebsocket.RawWebSocketTransport.initialize` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ستريمينجباس_ستريمينج_ترانسبورت_أساس` | `sockjs.tornado.transports.streamingbase.StreamingTransportBase` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ستريمينجباس_ستريمينج_ترانسبورت_أساس_سيند_كومبليت` | `sockjs.tornado.transports.streamingbase.StreamingTransportBase.send_complete` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ستريمينجباس_ستريمينج_ترانسبورت_أساس_شاولد_فينيش` | `sockjs.tornado.transports.streamingbase.StreamingTransportBase.should_finish` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ستريمينجباس_ستريمينج_ترانسبورت_أساس_نوتيفي_سينت` | `sockjs.tornado.transports.streamingbase.StreamingTransportBase.notify_sent` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ستريمينجباس_ستريمينج_ترانسبورت_أساس_ينيتياليز` | `sockjs.tornado.transports.streamingbase.StreamingTransportBase.initialize` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_كسهر_كسهر_بولينج_ترانسبورت` | `sockjs.tornado.transports.xhr.XhrPollingTransport` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_كسهر_كسهر_بولينج_ترانسبورت_بوست` | `sockjs.tornado.transports.xhr.XhrPollingTransport.post` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_كسهر_كسهر_بولينج_ترانسبورت_سيند_باك` | `sockjs.tornado.transports.xhr.XhrPollingTransport.send_pack` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_كسهر_كسهر_سيند_هاندلير` | `sockjs.tornado.transports.xhr.XhrSendHandler` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_كسهر_كسهر_سيند_هاندلير_بوست` | `sockjs.tornado.transports.xhr.XhrSendHandler.post` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_كسهرستريمينج_كسهر_ستريمينج_ترانسبورت` | `sockjs.tornado.transports.xhrstreaming.XhrStreamingTransport` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_كسهرستريمينج_كسهر_ستريمينج_ترانسبورت_بوست` | `sockjs.tornado.transports.xhrstreaming.XhrStreamingTransport.post` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_كسهرستريمينج_كسهر_ستريمينج_ترانسبورت_سيند_باك` | `sockjs.tornado.transports.xhrstreaming.XhrStreamingTransport.send_pack` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_هتملفيل_هتمل_ملف_ترانسبورت` | `sockjs.tornado.transports.htmlfile.HtmlFileTransport` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_هتملفيل_هتمل_ملف_ترانسبورت_جلب` | `sockjs.tornado.transports.htmlfile.HtmlFileTransport.get` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_هتملفيل_هتمل_ملف_ترانسبورت_سيند_باك` | `sockjs.tornado.transports.htmlfile.HtmlFileTransport.send_pack` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_هتملفيل_هتمل_ملف_ترانسبورت_ينيتياليز` | `sockjs.tornado.transports.htmlfile.HtmlFileTransport.initialize` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت` | `sockjs.tornado.transports.websocket.WebSocketTransport` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_افتح` | `sockjs.tornado.transports.websocket.WebSocketTransport.open` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_الو_درافت_76` | `sockjs.tornado.transports.websocket.WebSocketTransport.allow_draft76` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_اوتو_ديكود` | `sockjs.tornado.transports.websocket.WebSocketTransport.auto_decode` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_سيسيون_كلوسيد` | `sockjs.tornado.transports.websocket.WebSocketTransport.session_closed` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_سيند_باك` | `sockjs.tornado.transports.websocket.WebSocketTransport.send_pack` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_عند_أغلق` | `sockjs.tornado.transports.websocket.WebSocketTransport.on_close` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_عند_ميساج` | `sockjs.tornado.transports.websocket.WebSocketTransport.on_message` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_ويبسوكيت_ويب_سوكيت_ترانسبورت_ينيتياليز` | `sockjs.tornado.transports.websocket.WebSocketTransport.initialize` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_يفينتساورك_يفينت_ساورك_ترانسبورت` | `sockjs.tornado.transports.eventsource.EventSourceTransport` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_يفينتساورك_يفينت_ساورك_ترانسبورت_جلب` | `sockjs.tornado.transports.eventsource.EventSourceTransport.get` | دالة |
| `سوكجس_تورنادو_ترانسبورتس_يفينتساورك_يفينت_ساورك_ترانسبورت_سيند_باك` | `sockjs.tornado.transports.eventsource.EventSourceTransport.send_pack` | دالة |
| `سوكجس_تورنادو_راوتير_سوك_JS_راوتير` | `sockjs.tornado.router.SockJSRouter` | دالة |
| `سوكجس_تورنادو_راوتير_سوك_JS_راوتير_إنشاء_سيسيون` | `sockjs.tornado.router.SockJSRouter.create_session` | دالة |
| `سوكجس_تورنادو_راوتير_سوك_JS_راوتير_ابلي_راوتيس` | `sockjs.tornado.router.SockJSRouter.apply_routes` | دالة |
| `سوكجس_تورنادو_راوتير_سوك_JS_راوتير_برودكاست` | `sockjs.tornado.router.SockJSRouter.broadcast` | دالة |
| `سوكجس_تورنادو_راوتير_سوك_JS_راوتير_جلب_سيسيون` | `sockjs.tornado.router.SockJSRouter.get_session` | دالة |
| `سوكجس_تورنادو_راوتير_سوك_JS_راوتير_جلب_كونيكتيون_كلاس` | `sockjs.tornado.router.SockJSRouter.get_connection_class` | دالة |
| `سوكجس_تورنادو_ستاتيك_I_فرام_هاندلير` | `sockjs.tornado.static.IFrameHandler` | دالة |
| `سوكجس_تورنادو_ستاتيك_I_فرام_هاندلير_جلب` | `sockjs.tornado.static.IFrameHandler.get` | دالة |
| `سوكجس_تورنادو_ستاتيك_تشونكينج_تيست_هاندلير` | `sockjs.tornado.static.ChunkingTestHandler` | دالة |
| `سوكجس_تورنادو_ستاتيك_تشونكينج_تيست_هاندلير_بوست` | `sockjs.tornado.static.ChunkingTestHandler.post` | دالة |
| `سوكجس_تورنادو_ستاتيك_تشونكينج_تيست_هاندلير_ينيتياليز` | `sockjs.tornado.static.ChunkingTestHandler.initialize` | دالة |
| `سوكجس_تورنادو_ستاتيك_جريتينجس_هاندلير` | `sockjs.tornado.static.GreetingsHandler` | دالة |
| `سوكجس_تورنادو_ستاتيك_جريتينجس_هاندلير_جلب` | `sockjs.tornado.static.GreetingsHandler.get` | دالة |
| `سوكجس_تورنادو_ستاتيك_جريتينجس_هاندلير_ينيتياليز` | `sockjs.tornado.static.GreetingsHandler.initialize` | دالة |
| `سوكجس_تورنادو_ستاتيك_معلومات_هاندلير` | `sockjs.tornado.static.InfoHandler` | دالة |
| `سوكجس_تورنادو_ستاتيك_معلومات_هاندلير_جلب` | `sockjs.tornado.static.InfoHandler.get` | دالة |
| `سوكجس_تورنادو_ستاتيك_معلومات_هاندلير_ينيتياليز` | `sockjs.tornado.static.InfoHandler.initialize` | دالة |
| `سوكجس_تورنادو_سيسيون_أساس_سيسيون` | `sockjs.tornado.session.BaseSession` | دالة |
| `سوكجس_تورنادو_سيسيون_أساس_سيسيون_أغلق` | `sockjs.tornado.session.BaseSession.close` | دالة |
| `سوكجس_تورنادو_سيسيون_أساس_سيسيون_احذف_هاندلير` | `sockjs.tornado.session.BaseSession.remove_handler` | دالة |
| `سوكجس_تورنادو_سيسيون_أساس_سيسيون_برودكاست` | `sockjs.tornado.session.BaseSession.broadcast` | دالة |
| `سوكجس_تورنادو_سيسيون_أساس_سيسيون_جلب_أغلق_ريسون` | `sockjs.tornado.session.BaseSession.get_close_reason` | دالة |
| `سوكجس_تورنادو_سيسيون_أساس_سيسيون_ديليد_أغلق` | `sockjs.tornado.session.BaseSession.delayed_close` | دالة |
| `سوكجس_تورنادو_سيسيون_أساس_سيسيون_سيند_جسونيفيد` | `sockjs.tornado.session.BaseSession.send_jsonified` | دالة |
| `سوكجس_تورنادو_سيسيون_أساس_سيسيون_سيند_ميساج` | `sockjs.tornado.session.BaseSession.send_message` | دالة |
| `سوكجس_تورنادو_سيسيون_أساس_سيسيون_ضبط_هاندلير` | `sockjs.tornado.session.BaseSession.set_handler` | دالة |
| `سوكجس_تورنادو_سيسيون_أساس_سيسيون_فيريفي_حالة` | `sockjs.tornado.session.BaseSession.verify_state` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون` | `sockjs.tornado.session.Session` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_أغلق` | `sockjs.tornado.session.Session.close` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_إيقاف_هيرتبيت` | `sockjs.tornado.session.Session.stop_heartbeat` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_احذف_هاندلير` | `sockjs.tornado.session.Session.remove_handler` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_بدء_هيرتبيت` | `sockjs.tornado.session.Session.start_heartbeat` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_تأخير_هيرتبيت` | `sockjs.tornado.session.Session.delay_heartbeat` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_سيند_جسونيفيد` | `sockjs.tornado.session.Session.send_jsonified` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_سيند_ميساج` | `sockjs.tornado.session.Session.send_message` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_ضبط_هاندلير` | `sockjs.tornado.session.Session.set_handler` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_عند_احذف` | `sockjs.tornado.session.Session.on_delete` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_عند_ميساجيس` | `sockjs.tornado.session.Session.on_messages` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_فلوش` | `sockjs.tornado.session.Session.flush` | دالة |
| `سوكجس_تورنادو_سيسيون_سيسيون_فيريفي_حالة` | `sockjs.tornado.session.Session.verify_state` | دالة |
| `سوكجس_تورنادو_سيسيون_كونيكتيون_معلومات` | `sockjs.tornado.session.ConnectionInfo` | دالة |
| `سوكجس_تورنادو_سيسيون_كونيكتيون_معلومات_جلب_ارجومينت` | `sockjs.tornado.session.ConnectionInfo.get_argument` | دالة |
| `سوكجس_تورنادو_سيسيون_كونيكتيون_معلومات_جلب_كوكي` | `sockjs.tornado.session.ConnectionInfo.get_cookie` | دالة |
| `سوكجس_تورنادو_سيسيون_كونيكتيون_معلومات_جلب_هيدير` | `sockjs.tornado.session.ConnectionInfo.get_header` | دالة |
| `سوكجس_تورنادو_سيسيونكونتينير_سيسيون_كونتينير` | `sockjs.tornado.sessioncontainer.SessionContainer` | دالة |
| `سوكجس_تورنادو_سيسيونكونتينير_سيسيون_كونتينير_أضف` | `sockjs.tornado.sessioncontainer.SessionContainer.add` | دالة |
| `سوكجس_تورنادو_سيسيونكونتينير_سيسيون_كونتينير_احذف` | `sockjs.tornado.sessioncontainer.SessionContainer.remove` | دالة |
| `سوكجس_تورنادو_سيسيونكونتينير_سيسيون_كونتينير_انتهاء` | `sockjs.tornado.sessioncontainer.SessionContainer.expire` | دالة |
| `سوكجس_تورنادو_سيسيونكونتينير_سيسيون_كونتينير_جلب` | `sockjs.tornado.sessioncontainer.SessionContainer.get` | دالة |
| `سوكجس_تورنادو_سيسيونكونتينير_سيسيون_ميكسين` | `sockjs.tornado.sessioncontainer.SessionMixin` | دالة |
| `سوكجس_تورنادو_سيسيونكونتينير_سيسيون_ميكسين_بروموت` | `sockjs.tornado.sessioncontainer.SessionMixin.promote` | دالة |
| `سوكجس_تورنادو_سيسيونكونتينير_سيسيون_ميكسين_عند_احذف` | `sockjs.tornado.sessioncontainer.SessionMixin.on_delete` | دالة |
| `سوكجس_تورنادو_سيسيونكونتينير_سيسيون_ميكسين_هل_اليف` | `sockjs.tornado.sessioncontainer.SessionMixin.is_alive` | دالة |
| `سوكجس_تورنادو_كون_سوك_JS_كونيكتيون` | `sockjs.tornado.conn.SockJSConnection` | دالة |
| `سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_أغلق` | `sockjs.tornado.conn.SockJSConnection.close` | دالة |
| `سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_برودكاست` | `sockjs.tornado.conn.SockJSConnection.broadcast` | دالة |
| `سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_سيند` | `sockjs.tornado.conn.SockJSConnection.send` | دالة |
| `سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_عند_أغلق` | `sockjs.tornado.conn.SockJSConnection.on_close` | دالة |
| `سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_عند_افتح` | `sockjs.tornado.conn.SockJSConnection.on_open` | دالة |
| `سوكجس_تورنادو_كون_سوك_JS_كونيكتيون_عند_ميساج` | `sockjs.tornado.conn.SockJSConnection.on_message` | دالة |
| `سوكجس_تورنادو_ميجرات_ويبسوكيت_هاندلير` | `sockjs.tornado.migrate.WebsocketHandler` | دالة |
| `سوكجس_تورنادو_ميجرات_ويبسوكيت_هاندلير_افتح` | `sockjs.tornado.migrate.WebsocketHandler.open` | دالة |
| `سوكجس_تورنادو_ميجرات_ويبسوكيت_هاندلير_اكتب_ميساج` | `sockjs.tornado.migrate.WebsocketHandler.write_message` | دالة |
| `سوكجس_تورنادو_ميجرات_ويبسوكيت_هاندلير_عند_افتح` | `sockjs.tornado.migrate.WebsocketHandler.on_open` | دالة |
| `سوكجس_تورنادو_وتيل_اسينتشروناوس` | `sockjs.tornado.util.asynchronous` | دالة |
| `سوكجس_تورنادو_وتيل_بايتات_إلى_نص` | `sockjs.tornado.util.bytes_to_str` | دالة |
| `سوكجس_تورنادو_وتيل_نص_إلى_بايتات` | `sockjs.tornado.util.str_to_bytes` | دالة |
| `سوكجس_تورنادو_ويبسوكيت_سوك_JS_ويب_سوكيت_هاندلير` | `sockjs.tornado.websocket.SockJSWebSocketHandler` | دالة |
| `سوكجس_تورنادو_ويبسوكيت_سوك_JS_ويب_سوكيت_هاندلير_ابورت_كونيكتيون` | `sockjs.tornado.websocket.SockJSWebSocketHandler.abort_connection` | دالة |
| `سوكجس_تورنادو_ويبسوكيت_سوك_JS_ويب_سوكيت_هاندلير_تشيك_وريجين` | `sockjs.tornado.websocket.SockJSWebSocketHandler.check_origin` | دالة |
| `سوكجس_تورنادو_باسيهاندلير_CACHE_TIME` | `sockjs.tornado.basehandler.CACHE_TIME` | ثابت |
| `سوكجس_تورنادو_بروتو_ديسكونيكت_2` | `sockjs.tornado.proto.DISCONNECT` | ثابت |
| `سوكجس_تورنادو_بروتو_كونيكت` | `sockjs.tornado.proto.CONNECT` | ثابت |
| `سوكجس_تورنادو_بروتو_ميساج` | `sockjs.tornado.proto.MESSAGE` | ثابت |
| `سوكجس_تورنادو_بروتو_هيرتبيت` | `sockjs.tornado.proto.HEARTBEAT` | ثابت |
| `سوكجس_تورنادو_ترانسبورتس_هتملفيل_هتملفيل_HEAD` | `sockjs.tornado.transports.htmlfile.HTMLFILE_HEAD` | ثابت |
| `سوكجس_تورنادو_ستاتيك_أقصى_حجم` | `sockjs.tornado.static.MAXSIZE` | ثابت |
| `سوكجس_تورنادو_ستاتيك_يفرام_TEXT` | `sockjs.tornado.static.IFRAME_TEXT` | ثابت |
| `سوكجس_تورنادو_سيسيون_OPEN` | `sockjs.tornado.session.OPEN` | ثابت |
| `سوكجس_تورنادو_سيسيون_كلوسيد` | `sockjs.tornado.session.CLOSED` | ثابت |
| `سوكجس_تورنادو_سيسيون_كلوسينج` | `sockjs.tornado.session.CLOSING` | ثابت |
| `سوكجس_تورنادو_سيسيون_كونيكتينج` | `sockjs.tornado.session.CONNECTING` | ثابت |
| `سوكجس_تورنادو_وتيل_PY3` | `sockjs.tornado.util.PY3` | ثابت |
| `سوكجس_تورنادو_وتيل_أقصى_حجم` | `sockjs.tornado.util.MAXSIZE` | ثابت |
