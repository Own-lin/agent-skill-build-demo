# 系统设施与底层原理

本文件涵盖操作系统、网络通信、中间件及性能优化。

## 1. 操作系统与网络
*   **Linux**: 进程管理, 内存管理 (Page Cache, Swap), 文件系统 (Inode).
*   **网络协议**:
    *   **TCP/IP**: 三次握手/四次挥手, 拥塞控制, 滑动窗口.
    *   **HTTP/HTTPS**: 状态码, Header, TLS 握手流程.
    *   **QUIC/HTTP3**: 基于 UDP，解决队头阻塞。
*   **IO 模型**:
    *   **BIO**: 阻塞 IO，一连接一线程。
    *   **NIO**: 非阻塞 IO，Selector 多路复用 (Reactor 模式)。
    *   **AIO**: 异步 IO (Proactor 模式)。

## 2. 网络通信与中间件
*   **Netty**:
    *   Zero-Copy (零拷贝): DirectBuffer, FileRegion.
    *   EventLoop: 线程模型.
    *   Pipeline & ChannelHandler: 责任链模式处理报文.
*   **中间件**:
    *   **Redis**: 单线程模型优势, 跳表 (SkipList) 原理.
    *   **Kafka/RocketMQ**: 顺序写盘, 零拷贝 (sendfile/mmap).

## 3. 系统性能优化
*   **瓶颈识别**:
    *   **CPU**: Top -> jstack (死循环, 频繁GC).
    *   **Memory**: jmap -> MAT (泄漏, 大对象).
    *   **IO**: iostat (磁盘读写), netstat (网络积压).
*   **优化手段**:
    *   **池化**: 线程池, 连接池, 对象池.
    *   **异步化**: 消息队列削峰, CompletableFuture 并行调用.
    *   **缓存**: 多级缓存 (Local + Remote).

## 4. 物联网 (IoT) 通信
*   **协议**: MQTT (轻量级发布订阅), CoAP (基于UDP), Modbus (工业控制).
*   **边缘计算**: 边缘网关协议解析, 本地规则引擎, 断网续传.
