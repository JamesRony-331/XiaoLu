
package com.working.demo.utils;

import com.working.demo.exception.BusinessException;
import org.apache.commons.codec.digest.DigestUtils;
import org.apache.commons.lang3.RandomStringUtils;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.util.Arrays;

public class StringTools {

    /**
     * 校验参数是否满足条件，必须有非空条件。
     * 如果没有非空条件，则抛出业务异常。
     *
     * @param param 需要校验的对象，包含多个字段需要进行检查
     */
    public static void checkParam(Object param) {
        try {
            Field[] fields = param.getClass().getDeclaredFields();
            boolean notEmpty = false;
            for (Field field : fields) {
                String methodName = "get" + StringTools.upperCaseFirstLetter(field.getName());
                Method method = param.getClass().getMethod(methodName);
                Object object = method.invoke(param);
                if (object != null && object instanceof java.lang.String && !StringTools.isEmpty(object.toString())
                        || object != null && !(object instanceof java.lang.String)) {
                    notEmpty = true;
                    break;
                }
            }
            if (!notEmpty) {
                throw new BusinessException("多参数更新，删除，必须有非空条件");
            }
        } catch (BusinessException e) {
            throw e;
        } catch (Exception e) {
            e.printStackTrace();
            throw new BusinessException("校验参数是否为空失败");
        }
    }

    /**
     * 将字符串的第一个字母转为大写，其他字母保持原样
     * 如果第二个字母是大写，则不改变第一个字母
     *
     * @param field 字符串字段
     * @return 第一个字母大写的字符串
     */
    public static String upperCaseFirstLetter(String field) {
        if (isEmpty(field)) {
            return field;
        }
        //如果第二个字母是大写，第一个字母不大写
        if (field.length() > 1 && Character.isUpperCase(field.charAt(1))) {
            return field;
        }
        return field.substring(0, 1).toUpperCase() + field.substring(1);
    }

    /**
     * 检查字符串是否是纯数字
     *
     * @param str 待检查的字符串
     * @return 如果是纯数字，返回true；否则返回false
     */
    public static boolean isNumber(String str) {
        String checkNumber = "^[0-9]+$";
        if (null == str) {
            return false;
        }
        if (!str.matches(checkNumber)) {
            return false;
        }

        return true;
    }

    /**
     * 判断字符串是否为空
     * 为空的定义：null，空字符串，"null"，或包含单个字符的空字符
     *
     * @param str 待判断的字符串
     * @return 如果为空，返回true；否则返回false
     */
    public static boolean isEmpty(String str) {
        if (null == str || "".equals(str) || "null".equals(str) || " ".equals(str)) {
            return true;
        } else if ("".equals(str.trim())) {
            return true;
        }
        return false;
    }

    /**
     * 生成一个包含指定长度随机数字的字符串
     *
     * @param count 随机数字的长度
     * @return 生成的随机数字字符串
     */
    public static final String getRandomNumber(Integer count) {
        return RandomStringUtils.random(count, false, true);
    }

    /**
     * 生成一个包含指定长度随机字符的字符串
     * 字符包括字母和数字
     *
     * @param count 随机字符串的长度
     * @return 生成的随机字符字符串
     */
    public static final String getRandomString(Integer count) {
        return RandomStringUtils.random(count, true, true);
    }

    /**
     * 使用MD5算法对输入字符串进行加密
     *
     * @param originString 待加密的原始字符串
     * @return 加密后的MD5值
     */
    public static String encodeByMD5(String originString) {
        return StringTools.isEmpty(originString) ? null : DigestUtils.md5Hex(originString);
    }

    /**
     * 获取文件名的后缀（包括点号）
     *
     * @param fileName 文件名
     * @return 文件的后缀部分
     */
    public static String getFileSuffix(String fileName) {
        String suffix = fileName.substring(fileName.lastIndexOf("."));
        return suffix;
    }

    /**
     * 判断文件路径是否合法，避免路径穿越（`../`）攻击
     *
     * @param path 文件路径
     * @return 如果路径合法返回true，否则返回false
     */
    public static boolean pathIsOk(String path) {
        if (StringTools.isEmpty(path)) {
            return true;
        }
        if (path.contains("../") || path.contains("..")) {
            return false;
        }
        return true;
    }

    /**
     * 清理HTML标签，防止XSS攻击
     * 将 `<` 转为 `&lt;`，换行符转为 `<br>`
     *
     * @param content 包含HTML标签的内容
     * @return 清理后的内容
     */
    public static String cleanHtmlTag(String content) {
        if (isEmpty(content)) {
            return content;
        }
        content = content.replace("<", "&lt;");
        content = content.replace("", "<br>");
        content = content.replace("", "<br>");
        return content;
    }

    /**
     * 重置消息内容，将其清理HTML标签
     *
     * @param content 原始消息内容
     * @return 清理后的消息内容
     */
    public static String resetMessageContent(String content) {
        content = cleanHtmlTag(content);
        return content;
    }

    /**
     * 根据群组ID生成一个唯一的聊天会话ID
     * 通过MD5加密群组ID生成会话ID
     *
     * @param groupId 群组ID
     * @return 生成的聊天会话ID
     */
    public static final String getChatSessionId4Group(String groupId) {
        return encodeByMD5(groupId);
    }
}
