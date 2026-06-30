
package com.working.demo.utils;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONArray;
import com.alibaba.fastjson.JSONObject;
import com.alibaba.fastjson.serializer.SerializerFeature;
import com.working.demo.entity.enums.ResponseCodeEnum;
import com.working.demo.exception.BusinessException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.util.List;

public class JsonUtils {
    private static final Logger logger = LoggerFactory.getLogger(JsonUtils.class);

    /**
     * 序列化时使用的特性，包含将null值写入JSON的特性
     */
    public static SerializerFeature[] FEATURES = new SerializerFeature[]{SerializerFeature.WriteMapNullValue};

    /**
     * 将对象转换为 JSON 字符串。
     * 使用 `FEATURES` 中的特性来控制 JSON 格式化，比如包含 `null` 值。
     *
     * @param obj 需要转换为 JSON 的对象
     * @return 转换后的 JSON 字符串
     */
    public static String convertObj2Json(Object obj) {
        return JSON.toJSONString(obj, FEATURES);
    }

    /**
     * 将 JSON 字符串转换为指定类型的对象。
     * 如果转换过程中发生异常，会记录日志并抛出 `BusinessException`。
     *
     * @param json   需要转换的 JSON 字符串
     * @param classz 目标对象的类型
     * @param <T>    目标对象的类型
     * @return 转换后的对象
     * @throws BusinessException 如果 JSON 转换失败，抛出业务异常
     */
    public static <T> T convertJson2Obj(String json, Class<T> classz) {
        try {
            return JSONObject.parseObject(json, classz);
        } catch (Exception e) {
            logger.error("convertJson2Obj异常，json:{}", json);
            throw new BusinessException(ResponseCodeEnum.CODE_601);
        }
    }

    /**
     * 将 JSON 数组字符串转换为指定类型的对象列表。
     * 如果转换过程中发生异常，会记录日志并抛出 `BusinessException`。
     *
     * @param json   需要转换的 JSON 数组字符串
     * @param classz 目标对象类型
     * @param <T>    目标对象的类型
     * @return 转换后的对象列表
     * @throws BusinessException 如果 JSON 转换失败，抛出业务异常
     */
    public static <T> List<T> convertJsonArray2List(String json, Class<T> classz) {
        try {
            return JSONArray.parseArray(json, classz);
        } catch (Exception e) {
            logger.error("convertJsonArray2List,json:{}", json, e);
            throw new BusinessException(ResponseCodeEnum.CODE_601);
        }
    }
}     
