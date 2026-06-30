
package com.working.demo.utils;

import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.HashMap;
import java.util.Map;

public class DateUtil {

    // 锁对象用于线程安全操作
    private static final Object lockObj = new Object();

    // 存储日期格式化器的线程局部变量
    private static Map<String, ThreadLocal<SimpleDateFormat>> sdfMap = new HashMap<String, ThreadLocal<SimpleDateFormat>>();

    /**
     * 获取指定日期格式的 `SimpleDateFormat` 实例。
     * 使用 `ThreadLocal` 保证每个线程使用独立的 `SimpleDateFormat` 实例，
     * 避免线程安全问题。
     * 如果 `SimpleDateFormat` 不存在，则创建一个新的实例并缓存。
     *
     * @param pattern 日期格式模式（例如 "yyyy-MM-dd"）
     * @return 一个 `SimpleDateFormat` 实例
     */
    private static SimpleDateFormat getSdf(final String pattern) {
        // 获取当前线程的日期格式化器
        ThreadLocal<SimpleDateFormat> tl = sdfMap.get(pattern);

        // 如果没有找到对应的 `ThreadLocal<SimpleDateFormat>` 实例
        if (tl == null) {
            synchronized (lockObj) {
                // 再次检查，在加锁后可能已经被创建
                tl = sdfMap.get(pattern);
                if (tl == null) {
                    // 创建新的 `ThreadLocal<SimpleDateFormat>` 实例
                    tl = new ThreadLocal<SimpleDateFormat>() {
                        @Override
                        protected SimpleDateFormat initialValue() {
                            return new SimpleDateFormat(pattern);
                        }
                    };
                    // 将新创建的实例放入缓存
                    sdfMap.put(pattern, tl);
                }
            }
        }

        // 返回线程局部的 `SimpleDateFormat` 实例
        return tl.get();
    }

    /**
     * 格式化 `Date` 对象为指定格式的字符串。
     *
     * @param date    要格式化的 `Date` 对象
     * @param pattern 格式化的模式（例如 "yyyy-MM-dd"）
     * @return 格式化后的字符串
     */
    public static String format(Date date, String pattern) {
        return getSdf(pattern).format(date);
    }

    /**
     * 将指定格式的日期字符串解析为 `Date` 对象。
     * 如果解析失败，返回当前时间的 `Date` 对象。
     *
     * @param dateStr 日期字符串
     * @param pattern 日期格式模式（例如 "yyyy-MM-dd"）
     * @return 解析后的 `Date` 对象
     */
    public static Date parse(String dateStr, String pattern) {
        try {
            return getSdf(pattern).parse(dateStr);
        } catch (ParseException e) {
            // 如果解析失败，打印异常堆栈
            e.printStackTrace();
        }
        // 如果解析失败，返回当前时间
        return new Date();
    }
}
