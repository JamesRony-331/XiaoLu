
package com.working.demo.entity.constant;

public class Constants {

    public static final Integer ZERO = 0;

    public static final Integer ONE = 1;

    public static final Integer LENGTH_11 = 11;

    public static final Integer LENGTH_20 = 20;

    public static final Integer REDIS_KEY_EXPIRES_ONE_MIN = 60;

    public static final Integer REDIS_KEY_EXPIRES_DAY = REDIS_KEY_EXPIRES_ONE_MIN * 60 * 24;

    public static final String REDIS_KEY_WS_TOKEN = "chat:ws:token:";

    public static final String REDIS_KEY_WS_TOKEN_USERID = "chat:ws:token:userid";

    public static final String REDIS_KEY_WS_USER_HEART_BEAT = "chat:ws:user:heartbeat";
    public static final String spring_redis_database="0";
    public static final String spring_redis_host="127.0.0.1";
    public static final String spring_redis_port="6379";

}
